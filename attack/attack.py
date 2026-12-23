# 5. system atakowania - wybieranie pól przeciwnika
import pygame

from globalconfig import SHOT_WRONG, STATE
from surfaces.plansza import Plansza


class ChooseField:
    """Pozwala wybrać jedno pole na planszy przeciwnika i je potwierdzić."""

    border_color = (200, 40, 40)
    border_width = 3

    def __init__(self, board: Plansza) -> None:
        self.board = board  # plansza przeciwnika (obiekt Plansza)
        self.picked_field = None  # (wiersz, kolumna) albo None
        self.message = ""  # tekst do wyświetlenia graczowi

    def handle_event(self, event: pygame.Event) -> None:
        """Kliknięcie wybiera pole (zastępuje poprzednie)."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pole = self.board.pole_z_myszy(event.pos)
            if pole is None:
                return
            wiersz, kolumna = pole
            if self.board.pobierz_stan(kolumna, wiersz) in (STATE.HIT, STATE.MISS):
                self.message = SHOT_WRONG
                return
            self.picked_field = pole
            self.message = ""

    def draw(self, surface: pygame.Surface) -> None:
        """Rysuje ramkę wokół wybranego pola."""
        if self.picked_field is None:
            return
        wiersz, kolumna = self.picked_field
        r = self.board.rozmiar_pola
        ramka = pygame.Rect(self.board.x + kolumna * r, self.board.y + wiersz * r, r, r)
        pygame.draw.rect(surface, self.border_color, ramka, width=self.border_width)

    def potwierdz(self) -> tuple[int, int] | None:
        """Zwraca wybrane pole i czyści wybór (None, jeśli nic nie wybrano)."""
        pole = self.picked_field
        self.picked_field = None
        return pole

    def wyczysc(self) -> None:
        """Usuwa wybór bez strzału."""
        self.picked_field = None
        self.message = ""
