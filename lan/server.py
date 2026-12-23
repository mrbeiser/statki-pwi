# skrypt wymaga modułu websockets - pamiętaj o instalacji komendą pip install -r requirements.txt
#
#
#
# do uruchomienia serwera wykorzystaj komendę python -m lan.server
# plik należy uruchamiać z głównego katalogu (zostanie to naprawione po dodaniu pętli gry)
#
#
#
import asyncio
import json
import socket

import websockets
from websockets.asyncio.server import ServerConnection

from globalconfig import (
    BAD_MESSAGE,
    CONNECTION_SUCCESS,
    GAME_FULL,
    GAME_NOT_READY,
    GAME_SHOT_NOT_ALLOWED,
    LOCAL_IP,
    PORT,
    SHOT_HIT,
    SHOT_KILL,
    SHOT_MISS,
    SHOT_WRONG,
    STATE,
    MessageType,
)
from atak.strzal import oddaj_strzal
from surfaces.plansza import Plansza
class GameLAN:
<<<<<<< HEAD
    def __init__(self, board_1: Plansza, board_2: Plansza):
        self.player_1: ServerConnection = None
        self.player_2: ServerConnection = None
        self.current_turn: ServerConnection = None  # kto aktualnie strzela
        self.is_ready: dict = {
            "player_1": False,
            "player_2": False,
        }  # czy gracz skończył ustawiać statki
        self.board_1: Plansza = board_1
        self.board_2: Plansza = board_2
        self.ship_fields_p1: list[(int, int)] = None
        self.ship_fields_p2: list[(int, int)] = None
       
    def free_player_slot(self, connection):  # w razie utraty polaczenia - uwolnij slot
=======
    def __init__(self) -> None:
        self.player_1: ServerConnection | None = None
        self.player_2: ServerConnection | None = None
        self.current_turn: ServerConnection | None = None  # kto aktualnie strzela
        self.is_ready: dict[str, bool] = {
            "player_1": False,
            "player_2": False,
        }  # czy gracz skończył ustawiać statki

    def free_player_slot(
        self, connection: ServerConnection
    ) -> None:  # w razie utraty polaczenia - uwolnij slot
>>>>>>> english-my-polish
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
        try:
            message = json.loads(inc_message)
            message_type = message["type"]
        except (
            json.JSONDecodeError, KeyError, TypeError
        ) as e:  # wywoła się jak Jason się obrazi i nie będzie chciał rozpakować wiadomości
            print(f"Message from {role} failed to parse: {e}")
            out_message = self.prep_message(MessageType.ERROR, role, BAD_MESSAGE)
            await connection.send(out_message)
            return
        if message_type == MessageType.READY:
            self.is_ready[role] = True
            return
        elif message_type == MessageType.SHOT:
            try:
                x = message["x"]
                y = message["y"]
            except (
                        json.JSONDecodeError, KeyError, TypeError
                    ) as e:  # wywoła się jak Jason się obrazi i nie będzie chciał rozpakować wiadomości
                        print(f"Message from {role} failed to parse: {e}")
                        out_message = self.prep_message(MessageType.ERROR, role, BAD_MESSAGE)
                        await connection.send(out_message)
                        return
            if not self.is_ready["player_1"] or not self.is_ready["player_2"]:
                out_message = self.prep_message(MessageType.ERROR, role, GAME_NOT_READY)
                await connection.send(out_message)
                return
            if self.current_turn is not connection:
                out_message = self.prep_message(
                    MessageType.ERROR, role, GAME_SHOT_NOT_ALLOWED
                )
                await connection.send(out_message)
                return
            if role == "player_1":
                state = oddaj_strzal(self.board_1, y, x)
            else:
                state = oddaj_strzal(self.board_2, y, x)

<<<<<<< HEAD
            if state is STATE.MISS:
=======
            state = STATE.SHIP  # aktualnie hardcoduję to, gdy powstanie logika gry po prostu trzeba będzie sprawdzić co się dzieje na planszy
            response: (
                str  # tu trzymamy informację o tym co się stało (trafienie, pudło itd.)
            )
            if state is STATE.SHIP:
                ship_sunk = False  # w przyszłości należy sprawdzić co się faktycznie stało - na ten moment hardcoduję to na False dopóki nie mamy funkcji do sprawdzenia stanu pola
                if ship_sunk:
                    response = SHOT_KILL
                else:
                    response = SHOT_HIT
            elif state is STATE.MISS:
                response = SHOT_MISS
>>>>>>> english-my-polish
                self.current_turn = self.get_opponent(
                    connection
                )  # jeśli gracz nie trafi - jego tura się kończy, następuje ruch przeciwnika


        else:
            print(f"[UWAGA!] Nieznany typ wiadomości od {role}: {message_type}")
            return

        out_message = self.prep_message(MessageType.SHOT_RESULT, role, state)
        await connection.send(out_message)

    def prep_message(self, payload_type: MessageType, role: str, response: str) -> str:
        return json.dumps(
            {"type": payload_type, "role": role, "response": response},
            ensure_ascii=False,
        )


def get_host_ip() -> (
    str
):  # moze nie dzialac na niektorych distro, do naprawienia w przyszlosci
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    return ip


async def handler(connection: ServerConnection) -> None:
    role: str | None = None
    try:
        if game.player_1 is None:  # jesli slot nie jest zajety -> zajmij
            game.player_1 = connection
            role = "player_1"
        elif game.player_2 is None:
            game.player_2 = connection
            role = "player_2"
            game.current_turn = (
                game.player_1
            )  # skoro wszyscy się połączyli - ustawmy kto zaczyna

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
            )  # wyświetl wiadomość, wyślij odpowiedź (sukces)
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


async def start_server() -> None:

    async with websockets.serve(handler, LOCAL_IP, PORT, close_timeout=1):
        print("Server running")
        print("Your ip is ", get_host_ip(), f"at port {PORT}")

        await asyncio.Future()  # runs forever


game = GameLAN()
asyncio.run(start_server())
