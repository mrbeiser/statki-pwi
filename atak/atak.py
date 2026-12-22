# 5. system atakowania - wybieranie pól przeciwnika
import pygame
from globalconfig import STATE, SHOT_WRONG


class WyborAtaku:
    """Pozwala wybrać jedno pole na planszy przeciwnika i je potwierdzić."""

    KOLOR_RAMKI = (200, 40, 40)
    GRUBOSC_RAMKI = 3

    def __init__(self, plansza):
        self.plansza = plansza      # plansza przeciwnika (obiekt Plansza)
        self.wybrane_pole = None    # (wiersz, kolumna) albo None
        self.komunikat = ""         # tekst do wyświetlenia graczowi

    def handle_event(self, event):
        """Kliknięcie wybiera pole (zastępuje poprzednie)."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pole = self.plansza.pole_z_myszy(event.pos)
            if pole is None:
                return
            wiersz, kolumna = pole
            if self.plansza.pobierz_stan(kolumna, wiersz) in (STATE.HIT, STATE.MISS):
                self.komunikat = SHOT_WRONG
                return
            self.wybrane_pole = pole
            self.komunikat = ""

    def draw(self, surface):
        """Rysuje ramkę wokół wybranego pola."""
        if self.wybrane_pole is None:
            return
        wiersz, kolumna = self.wybrane_pole
        r = self.plansza.rozmiar_pola
        ramka = pygame.Rect(self.plansza.x + kolumna * r,
                            self.plansza.y + wiersz * r, r, r)
        pygame.draw.rect(surface, self.KOLOR_RAMKI, ramka,
                         width=self.GRUBOSC_RAMKI)

    def potwierdz(self):
        """Zwraca wybrane pole i czyści wybór (None, jeśli nic nie wybrano)."""
        pole = self.wybrane_pole
        self.wybrane_pole = None
        return pole

    def wyczysc(self):
        """Usuwa wybór bez strzału."""
        self.wybrane_pole = None
        self.komunikat = ""