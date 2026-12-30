"""Interfejs meczu LAN: ustawienie floty, start z serwera, a następnie tury strzałów."""

from queue import Empty

import pygame

from globalconfig import (
    BAD_MESSAGE,
    HEIGHT,
    LENGTH,
    SHOT_HIT,
    SHOT_KILL,
    SHOT_MISS,
    SHOT_WRONG,
    STATE,
    WIDTH,
    MessageType,
)
from lan.client import LANClient
from lan.fleet import Fleet
from scenes.scene import Scene
from select_cell.uklad_plansz import boards_positions
from ship_placement.main_loop import ShipPlacement
from surfaces.board import Board
from surfaces.button import Button


KOLOR_TEKSTU = (83, 30, 59)
KOLOR_TLA = (255, 192, 203)


class GameClient(Scene):
    """Scena Pygame; serwer pozostaje źródłem prawdy o gotowości i turze."""

    def __init__(self, manager, ip: str):
        super().__init__(manager)
        player_x, opponent_x, board_y = boards_positions()
        self.font = pygame.font.Font(None, 23)
        self.font_description = pygame.font.Font(None, 26)
        self.font_title = pygame.font.Font(None, 36)
        self.board = Board(player_x, board_y, show_ships=True)
        self.opponent_board = Board(opponent_x, board_y, show_ships=False)
        self.placement = ShipPlacement(
            self.board, self.font, self.font_description
        )
        self.client = LANClient(ip)
        self.client.start()
        self.connected = False
        self.ready_pending = False
        self.last_submitted_fleet: Fleet | None = None
        self.phase = "placing"
        self.my_turn = False
        self.game_over = False
        self.shot_pending = False
        self.selected_shot: tuple[int, int] | None = None
        self.status = "Łączenie z serwerem..."
        self.shot_button = Button(
            WIDTH // 2 - 75,
            700,
            150,
            50,
            "blue",
            "Strzel",
            self.shoot,
        )

    def handle_event(self, event):
        self.update_status()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import MainMenu

            self.manager.change(MainMenu(self.manager))
            return

        if self.phase == "placing":
            self.placement.handle_event(event)
            self.send_ready_fleet()
            return

        if self.phase == "playing":
            if (
                event.type == pygame.MOUSEBUTTONDOWN
                and event.button == 1
                and self.my_turn
                and not self.shot_pending
                and not self.game_over
            ):
                cell = self.opponent_board.cell_from_mouse(event.pos)
                if cell is not None and self.opponent_board.get_state(*cell) not in (
                    STATE.HIT,
                    STATE.MISS,
                ):
                    self.opponent_board.clear_selection()
                    self.opponent_board.select(*cell)
                    self.selected_shot = cell

            self.shot_button.handle_event(event)

    def draw(self, screen):
        self.update_status()
        if self.phase == "placing":
            self.send_ready_fleet()
            screen.fill(KOLOR_TLA)
            self._draw_text(screen, self.font_title, "USTAW STATKI", WIDTH // 2, 12, True)
            self.board.draw(
                screen, self.font, self.font_description, "TWOJA PLANSZA"
            )
            self._draw_text(
                screen, self.font_title, self.placement.text, WIDTH // 2, 640, True
            )
            self._draw_text(
                screen,
                self.font_description,
                "Lewy - dodaj | Prawy - usuń | Enter - zatwierdź | Esc - menu",
                WIDTH // 2,
                HEIGHT - 42,
                True,
            )
            self._draw_text(
                screen,
                self.font_description,
                self.status,
                WIDTH // 2,
                HEIGHT - 78,
                True,
            )
            return

        screen.fill(KOLOR_TLA)
        self._draw_text(screen, self.font_title, "GRA LAN", WIDTH // 2, 12, True)
        self.board.draw(screen, self.font, self.font_description, "TWOJA PLANSZA")
        self.opponent_board.draw(
            screen, self.font, self.font_description, "PLANSZA PRZECIWNIKA"
        )
        self._draw_text(
            screen,
            self.font_description,
            self.status,
            WIDTH // 2,
            610,
            True,
        )

        if self.game_over:
            return
        if self.shot_pending:
            self._draw_text(
                screen,
                self.font_description,
                "Oczekiwanie na wynik strzału...",
                WIDTH // 2,
                660,
                True,
            )
        elif self.my_turn:
            self._draw_text(
                screen,
                self.font_description,
                "Wybierz pole przeciwnika, potem kliknij Strzel.",
                WIDTH // 2,
                660,
                True,
            )
            self.shot_button.draw(screen)
        else:
            self._draw_text(
                screen,
                self.font_description,
                "Oczekiwanie na ruch przeciwnika.",
                WIDTH // 2,
                660,
                True,
            )

    def send_ready_fleet(self) -> None:
        # draw() wywołuje tę metodę co klatkę; ponowne READY wymaga zmiany floty.
        if self.phase != "placing":
            return
        if self.board.fleet or self.placement.find_unconfirmed() is not None:
            if not self.ready_pending:
                self.last_submitted_fleet = None
            return

        ships = self.get_fleet_coordinates()
        # Sygnatura krotek pozwala rozpoznać, czy flota różni się od poprzedniego READY.
        signature = tuple(
            tuple((column, row) for column, row in ship) for ship in ships
        )
        if (
            not self.connected
            or self.ready_pending
            or signature == self.last_submitted_fleet
        ):
            return

        if self.client.send_ready(ships):
            self.last_submitted_fleet = signature
            self.ready_pending = True
            self.status = "Wysłano flotę; oczekiwanie na odpowiedź serwera."

    def get_fleet_coordinates(self) -> Fleet:
        """Dzieli pola na statki, łącząc wyłącznie sąsiadów stykających się bokiem."""
        remaining = {
            (column, row)
            for column in range(LENGTH)
            for row in range(LENGTH)
            if self.board.get_state(column, row) is STATE.SHIP
        }
        ships = []
        while remaining:
            start = min(remaining)
            remaining.remove(start)
            ship = [start]
            pending = [start]
            while pending:
                column, row = pending.pop()
                for neighbor in (
                    (column - 1, row),
                    (column + 1, row),
                    (column, row - 1),
                    (column, row + 1),
                ):
                    if neighbor in remaining:
                        remaining.remove(neighbor)
                        ship.append(neighbor)
                        pending.append(neighbor)
            ships.append(tuple(sorted(ship)))
        return tuple(ships)

    def shoot(self) -> None:
        if (
            not self.my_turn
            or self.shot_pending
            or self.game_over
            or self.selected_shot is None
        ):
            return

        column, row = self.selected_shot
        if self.client.send_shot(column, row):
            self.shot_pending = True
            self.status = "Wysłano strzał."

    def update_status(self) -> None:
        """Opróżnia kolejkę sieciową na wątku Pygame i aktualizuje stan sceny."""
        while True:
            try:
                message = self.client.events.get_nowait()
            except Empty:
                return

            message_type = message.get("type")
            if message_type == "connected":
                self.connected = True
                self.status = "Połączono. Ustaw flotę."
            elif message_type == "connection_error":
                self.connected = False
                self.ready_pending = False
                self.shot_pending = False
                self.status = f"Błąd połączenia: {message.get('message', '')}"
            elif message_type == MessageType.READY_RESULT:
                self.update_ready_status(message.get("response"))
            elif message_type == MessageType.GAME_STARTED:
                response = message.get("response")
                if isinstance(response, dict):
                    self.phase = "playing"
                    self.my_turn = response.get("your_turn") is True
                    self.status = (
                        "Twoja tura." if self.my_turn else "Tura przeciwnika."
                    )
            elif message_type == MessageType.SHOT_RESULT:
                self.update_shot_status(message.get("response"))
            elif message_type == MessageType.GAME_OVER:
                response = message.get("response")
                if isinstance(response, dict) and type(response.get("you_won")) is bool:
                    self.game_over = True
                    self.my_turn = False
                    self.shot_pending = False
                    self.status = "Wygrana!" if response["you_won"] else "Przegrana."
            elif message_type == MessageType.ERROR:
                response = message.get("response")
                self.status = response if isinstance(response, str) else BAD_MESSAGE
                self.ready_pending = False
                self.shot_pending = False

    def update_ready_status(self, response) -> None:
        self.ready_pending = False
        if isinstance(response, dict) and response.get("accepted") is True:
            self.status = "Flota zaakceptowana."
            return

        reason = (
            response.get("reason", BAD_MESSAGE)
            if isinstance(response, dict)
            else BAD_MESSAGE
        )
        self.status = f"Flota odrzucona: {reason}"

    def update_shot_status(self, response) -> None:
        if not isinstance(response, dict):
            self.status = BAD_MESSAGE
            self.shot_pending = False
            return

        column = response.get("column")
        row = response.get("row")
        your_shot = response.get("your_shot")
        your_turn = response.get("your_turn")
        result = response.get("result")
        if (
            type(column) is not int
            or type(row) is not int
            or not (0 <= column < LENGTH and 0 <= row < LENGTH)
            or type(your_shot) is not bool
            or type(your_turn) is not bool
            or not isinstance(result, str)
        ):
            self.status = BAD_MESSAGE
            self.shot_pending = False
            return

        if result in (SHOT_HIT, SHOT_KILL, SHOT_MISS):
            # `your_shot` wskazuje planszę; `your_turn` z serwera rozstrzyga następną turę.
            board = self.opponent_board if your_shot else self.board
            state = STATE.MISS if result == SHOT_MISS else STATE.HIT
            board.set_state(column, row, state)

        self.my_turn = your_turn
        self.shot_pending = False
        self.selected_shot = None
        self.opponent_board.clear_selection()
        self.status = result

    def _draw_text(
        self, screen, font, text: str, x: int, y: int, centered: bool = False
    ) -> None:
        surface = font.render(text, True, KOLOR_TEKSTU)
        if centered:
            x -= surface.get_width() // 2
        screen.blit(surface, (x, y))
