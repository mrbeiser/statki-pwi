# 5. system atakowania - wybieranie pól przeciwnika
import pygame

from globalconfig import SHOT_WRONG, STATE
from surfaces.board import Board


class ChooseCell:
    """Pozwala wybrać jedno pole na planszy przeciwnika i je potwierdzić."""

    border_color = (200, 40, 40)
    border_width = 3

    def __init__(self, board: Board) -> None:
        self.board = board  # plansza przeciwnika (obiekt Plansza)
        self.selected_cell: tuple[int, int] | None = None  # (wiersz, kolumna) albo None
        self.message = ""  # tekst do wyświetlenia graczowi

    def handle_event(self, event: pygame.Event) -> None:
        """Kliknięcie wybiera pole (zastępuje poprzednie)."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            cell = self.board.cell_from_mouse(event.pos)
            if cell is None:
                return
            column, row = cell
            if self.board.get_state(column, row) in (STATE.HIT, STATE.MISS):
                self.message = SHOT_WRONG
                return
            self.selected_cell = cell
            self.message = ""

    def draw(self, surface: pygame.Surface) -> None:
        """Rysuje ramkę wokół wybranego pola."""
        if self.selected_cell is None:
            return
        column, row = self.selected_cell
        cell_size = self.board.cell_size
        rectangle = pygame.Rect(
            self.board.x + column * cell_size,
            self.board.y + row * cell_size,
            cell_size,
            cell_size,
        )
        pygame.draw.rect(surface, self.border_color, rectangle, width=self.border_width)

    def confirm(self) -> tuple[int, int] | None:
        """Zwraca wybrane pole i czyści wybór (None, jeśli nic nie wybrano)."""
        cell = self.selected_cell
        self.selected_cell = None
        return cell

    def clear(self) -> None:
        """Usuwa wybór bez strzału."""
        self.selected_cell = None
        self.message = ""
