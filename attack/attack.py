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
        self.selected_cell = None  # (wiersz, kolumna) albo None
        self.message = ""  # tekst do wyświetlenia graczowi

    def handle_event(self, event: pygame.Event) -> None:
        """Kliknięcie wybiera pole (zastępuje poprzednie)."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pole = self.board.cell_from_mouse(event.pos)
            if pole is None:
                return
            wiersz, kolumna = pole
            if self.board.get_state(kolumna, wiersz) in (STATE.HIT, STATE.MISS):
                self.message = SHOT_WRONG
                return
            self.selected_cell = pole
            self.message = ""

    def draw(self, surface: pygame.Surface) -> None:
        """Rysuje ramkę wokół wybranego pola."""
        if self.selected_cell is None:
            return
        wiersz, kolumna = self.selected_cell
        r = self.board.cell_size
        ramka = pygame.Rect(self.board.x + kolumna * r, self.board.y + wiersz * r, r, r)
        pygame.draw.rect(surface, self.border_color, ramka, width=self.border_width)

    def potwierdz(self) -> tuple[int, int] | None:
        """Zwraca wybrane pole i czyści wybór (None, jeśli nic nie wybrano)."""
        pole = self.selected_cell
        self.selected_cell = None
        return pole

    def wyczysc(self) -> None:
        """Usuwa wybór bez strzału."""
        self.selected_cell = None
        self.message = ""
