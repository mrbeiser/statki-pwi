from queue import Empty

import pygame

from globalconfig import BAD_MESSAGE, HEIGHT, LENGTH, STATE, WIDTH
from lan.client import LANClient
from lan.fleet import Fleet
from scenes.scene import Scene
from select_cell.uklad_plansz import boards_positions
from ship_placement.main_loop import ShipPlacement
from surfaces.board import Board


class GameClient(Scene):
    def __init__(self, manager, ip: str):
        super().__init__(manager)
        board_x, _, board_y = boards_positions()
        self.font = pygame.font.Font(None, 23)
        self.font_description = pygame.font.Font(None, 26)
        self.font_title = pygame.font.Font(None, 36)
        self.board = Board(board_x, board_y)
        self.placement = ShipPlacement(
            self.board, self.font, self.font_description
        )
        self.client = LANClient(ip)
        self.client.start()
        self.connected = False
        self.ready_pending = False
        self.last_submitted_fleet: Fleet | None = None
        self.status = "Łączenie z serwerem..."

    def handle_event(self, event):
        self.update_status()
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import MainMenu

            self.manager.change(MainMenu(self.manager))
            return

        self.placement.handle_event(event)
        self.send_ready_fleet()

    def draw(self, screen):
        self.update_status()
        self.send_ready_fleet()
        screen.fill((255, 192, 203))
        self._draw_text(screen, self.font_title, "USTAW STATKI", WIDTH // 2, 12, True)
        self.board.draw(
            screen, self.font, self.font_description, "TWOJA PLANSZA"
        )
        self._draw_text(screen, self.font_title, self.placement.text, WIDTH // 2, 640, True)
        self._draw_text(
            screen,
            self.font_description,
            "Lewy - dodaj | Prawy - usuń | Enter - zatwierdź | Esc - menu",
            WIDTH // 2,
            HEIGHT - 42,
            True,
        )
        self._draw_text(
            screen, self.font_description, self.status, WIDTH // 2, HEIGHT - 78, True
        )

    def send_ready_fleet(self) -> None:
        if self.board.fleet or self.placement.find_unconfirmed() is not None:
            if not self.ready_pending:
                # Do not retry the same rejected layout every frame.
                self.last_submitted_fleet = None
            return

        ships = self.get_fleet_coordinates()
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
        # Sąsiednie pola tworzą statek; ekran ustawiania nie pozwala stykać statków.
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

    def update_status(self) -> None:
        while True:
            try:
                message = self.client.events.get_nowait()
            except Empty:
                return

            if message.get("type") == "connected":
                self.connected = True
                self.status = "Połączono. Ustaw flotę."
            elif message.get("type") == "connection_error":
                self.connected = False
                self.status = f"Błąd połączenia: {message.get('message', '')}"
            elif message.get("type") == "ready_result":
                response = message.get("response")
                self.ready_pending = False
                if isinstance(response, dict) and response.get("accepted") is True:
                    self.status = "Flota zaakceptowana."
                else:
                    reason = (
                        response.get("reason", BAD_MESSAGE)
                        if isinstance(response, dict)
                        else BAD_MESSAGE
                    )
                    self.status = f"Flota odrzucona: {reason}"

    def _draw_text(
        self, screen, font, text: str, x: int, y: int, centered: bool = False
    ) -> None:
        surface = font.render(text, True, (83, 30, 59))
        if centered:
            x -= surface.get_width() // 2
        screen.blit(surface, (x, y))
