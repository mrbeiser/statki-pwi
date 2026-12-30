"""Serwer autorytatywny dla pojedynczego meczu LAN.

Serwer przypisuje role dwóm połączeniom, przyjmuje i waliduje READY,
a po gotowości obu graczy rozpoczyna mecz i rozstrzyga wszystkie strzały.
"""

import asyncio
from functools import partial
import json
import random
import socket

import websockets
from websockets.asyncio.server import ServerConnection

from globalconfig import (
    BAD_MESSAGE,
    CONNECTION_SUCCESS,
    GAME_FULL,
    GAME_ALREADY_OVER,
    GAME_NOT_READY,
    GAME_SHOT_NOT_ALLOWED,
    LENGTH,
    LOCAL_IP,
    PORT,
    READY_GAME_STARTED,
    SHOT_HIT,
    SHOT_KILL,
    SHOT_MISS,
    SHOT_WRONG,
    MessageType,
)
from lan.fleet import Fleet, validate_fleet


class GameLAN:
    """Autorytatywny stan meczu: zapisuje zaakceptowane floty i rozstrzyga strzały."""

    def __init__(self) -> None:
        self.player_1: ServerConnection | None = None
        self.player_2: ServerConnection | None = None
        self.current_turn: ServerConnection | None = None  # kto aktualnie strzela
        # Mapy używają ról przydzielonych przez serwer, by oddzielić stan obu graczy.
        self.is_ready: dict[str, bool] = {
            "player_1": False,
            "player_2": False,
        }  # czy gracz skończył ustawiać statki
        self.fleets: dict[str, Fleet] = {}
        self.shots: dict[str, set[tuple[int, int]]] = {
            "player_1": set(),
            "player_2": set(),
        }
        self.hits: dict[str, set[tuple[int, int]]] = {
            "player_1": set(),
            "player_2": set(),
        }
        self.game_started = False
        self.game_over = False

    def free_player_slot(
        self, connection: ServerConnection
    ) -> None:  # w razie utraty polaczenia - uwolnij slot
        if connection is self.player_1:
            self.player_1 = None
        elif connection is self.player_2:
            self.player_2 = None

    def get_opponent(self, connection: ServerConnection) -> ServerConnection | None:
        if connection is self.player_1:
            return self.player_2
        else:
            return self.player_1

    async def handle_message(
        self, connection: ServerConnection, role: str, inc_message: str | bytes
    ) -> None:
        """Parsuje kopertę klienta; błędna wiadomość nie przechodzi do logiki gry."""
        try:
            message = json.loads(inc_message)
            message_type = message["type"]
        except (
            json.JSONDecodeError
        ):  # Treść nie jest poprawnym JSON-em.
            print(f"Nie udało się sparsować wiadomości od gracza {role}")
            out_message = self.prep_message(MessageType.ERROR, role, BAD_MESSAGE)
            await connection.send(out_message)
            return
        except KeyError:  # Koperta nie zawiera wymaganego pola `type`.
            print(
                f"Nie udało się odczytać typu wiadomości od gracza {role} - błędny format"
            )
            out_message = self.prep_message(MessageType.ERROR, role, BAD_MESSAGE)
            await connection.send(out_message)
            return
        except TypeError:  # JSON ma nieoczekiwany typ, np. tablicę zamiast obiektu.
            print(f"Nieprawidłowy format wiadomości od {role}")
            out_message = self.prep_message(MessageType.ERROR, role, BAD_MESSAGE)
            await connection.send(out_message)
            return
        if message_type == MessageType.READY:
            response = message.get("response")
            ships = response.get("ships") if isinstance(response, dict) else None
            validated_fleet = validate_fleet(ships)
            if isinstance(validated_fleet, str):
                reason = validated_fleet
            elif self.game_started:
                reason = READY_GAME_STARTED
            else:
                # READY może podmienić flotę przed startem; przypisujemy ją dopiero po walidacji.
                self.fleets[role] = validated_fleet
                self.is_ready[role] = True
                reason = None
            # Najpierw potwierdzamy READY; klient dostaje wynik przed ewentualnym startem gry.
            await connection.send(
                self.prep_message(
                    MessageType.READY_RESULT,
                    role,
                    {"accepted": reason is None, "reason": reason},
                )
            )
            if (
                reason is None
                and all(self.is_ready.values())
                and not self.game_started
                and self.player_1 is not None
                and self.player_2 is not None
            ):
                # Losujemy turę tylko raz, gdy oba poprawne READY i oba połączenia są obecne.
                self.current_turn = random.choice((self.player_1, self.player_2))
                self.game_started = True
                for player_role, player in (
                    ("player_1", self.player_1),
                    ("player_2", self.player_2),
                ):
                    if player is None:
                        continue
                    await player.send(
                        self.prep_message(
                            MessageType.GAME_STARTED,
                            player_role,
                            {"your_turn": player is self.current_turn},
                        )
                    )
            return
        elif message_type == MessageType.SHOT:
            await self.handle_shot(connection, role, message)
            return
        else:
            print(f"[UWAGA!] Nieznany typ wiadomości od {role}: {message_type}")
            return

    async def handle_shot(
        self, connection: ServerConnection, role: str, message: dict
    ) -> None:
        """Weryfikuje strzał, aktualizuje stan i rozsyła wynik obu graczom."""
        if self.game_over:
            error = GAME_ALREADY_OVER
        elif not all(self.is_ready.values()) or not self.game_started:
            error = GAME_NOT_READY
        elif self.current_turn is not connection:
            error = GAME_SHOT_NOT_ALLOWED
        else:
            error = None

        if error is not None:
            await connection.send(self.prep_message(MessageType.ERROR, role, error))
            return

        response = message.get("response")
        if not isinstance(response, dict):
            await connection.send(
                self.prep_message(MessageType.ERROR, role, BAD_MESSAGE)
            )
            return

        column = response.get("column")
        row = response.get("row")
        if (
            type(column) is not int
            or type(row) is not int
            or not (0 <= column < LENGTH and 0 <= row < LENGTH)
        ):
            await connection.send(
                self.prep_message(MessageType.ERROR, role, BAD_MESSAGE)
            )
            return

        coordinate = (column, row)
        if coordinate in self.shots[role]:
            # Powtórzenie nie zmienia planszy ani tury.
            await connection.send(
                self.prep_message(
                    MessageType.SHOT_RESULT,
                    role,
                    {
                        "column": column,
                        "row": row,
                        "result": SHOT_WRONG,
                        "your_shot": True,
                        "your_turn": True,
                    },
                )
            )
            return

        target_role = "player_2" if role == "player_1" else "player_1"
        target_fleet = self.fleets[target_role]
        self.shots[role].add(coordinate)

        # Trafienie zachowuje turę; dopiero pudło przekazuje ją przeciwnikowi.
        ship = next(
            (set(cells) for cells in target_fleet if coordinate in cells), None
        )
        if ship is None:
            result = SHOT_MISS
            self.current_turn = self.get_opponent(connection)
        else:
            self.hits[target_role].add(coordinate)
            result = (
                SHOT_KILL
                if ship.issubset(self.hits[target_role])
                else SHOT_HIT
            )

        game_over = all(
            set(cells).issubset(self.hits[target_role]) for cells in target_fleet
        )
        if game_over:
            self.game_over = True
            self.current_turn = None

        # Ten sam wynik opisuje obie strony, ale `your_shot` i `your_turn` zależą od odbiorcy.
        for player_role, player in (
            ("player_1", self.player_1),
            ("player_2", self.player_2),
        ):
            if player is None:
                continue
            await player.send(
                self.prep_message(
                    MessageType.SHOT_RESULT,
                    player_role,
                    {
                        "column": column,
                        "row": row,
                        "result": result,
                        "your_shot": player_role == role,
                        "your_turn": player is self.current_turn,
                    },
                )
            )

        if game_over:
            # Dopiero po trafieniu wszystkich pól floty serwer kończy mecz.
            for player_role, player in (
                ("player_1", self.player_1),
                ("player_2", self.player_2),
            ):
                if player is None:
                    continue
                await player.send(
                    self.prep_message(
                        MessageType.GAME_OVER,
                        player_role,
                        {"you_won": player_role == role},
                    )
                )

    def prep_message(
        self, payload_type: MessageType, role: str, response: str | dict
    ) -> str:
        """Buduje wspólną kopertę odpowiedzi serwera: typ, rola odbiorcy i dane."""
        return json.dumps(
            {"type": payload_type, "role": role, "response": response},
            ensure_ascii=False,
        )


def get_host_ip() -> (
    str
):  
    """Odczytuje lokalny adres IP wybrany przez system dla połączenia UDP."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    s.connect(("8.8.8.8", 80))
    ip = (s.getsockname()[0])
    s.close()
    return ip


async def handler(game: GameLAN, connection: ServerConnection) -> None:
    """Przydziela jedno z dwóch miejsc i przekazuje wiadomości do stanu meczu."""
    role: str | None = None
    try:
        # Rolę wybiera serwer; klient nie może sam wskazać, którym graczem jest.
        if game.player_1 is None:  # jesli slot nie jest zajety -> zajmij
            game.player_1 = connection
            role = "player_1"
        elif game.player_2 is None:
            game.player_2 = connection
            role = "player_2"
        else:
            await connection.send(
                GAME_FULL
            )  # jesli wszystkie sloty sa zajęte -> rzuć komunikat
            return

        print(f"{role} connected")
        await connection.send(CONNECTION_SUCCESS)

        async for message in connection:
            await game.handle_message(
                connection, role, message
            )
    except websockets.ConnectionClosedOK:
        print(f"Gracz {role} rozłączył się poprawnie.")
    except websockets.ConnectionClosedError:
        print(f"Gracz {role} rozłączył się na skutek błędu.")
    except websockets.WebSocketException as e:
        print(f"Wystąpił nieznany błąd: {e}")
    finally:  # jeśli gracz się odłączy - uwolnij slot
        if role is not None:
            print(f"{role} disconnected")
        game.free_player_slot(connection)


async def start_server(game: GameLAN) -> None:
    """Nasłuchuje połączeń i utrzymuje serwer aktywny przez cały mecz."""
    async with websockets.serve(
        partial(handler, game), LOCAL_IP, PORT, close_timeout=1
    ):  # partial wiąże stan meczu z handlerem każdego połączenia.
        print("Your ip is ", get_host_ip(), f"at port {PORT}")

        await asyncio.Future()  # runs forever


def start_host() -> None:
    game = GameLAN()
    asyncio.run(start_server(game))