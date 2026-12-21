# 5. system atakowania - wybieranie pól przeciwnika
import pygame
import globalconfig
from wybor_pol.uklad_plansz import pozycje_plansz, ktora_plansza
from wybor_pol.wybieranie_pol import wybierz_pole


class WyborAtaku:
    """Pozwala wybrać jedno pole na planszy przeciwnika i je potwierdzić."""

    KOLOR_RAMKI = (200, 40, 40)
    GRUBOSC_RAMKI = 3

    def __init__(self):
        self.wybrane_pole = None  # (wiersz, kolumna) albo None

    def handle_event(self, event):
        """Kliknięcie na planszy przeciwnika wybiera pole (zastępuje poprzednie)."""
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            print("klik:", event.pos, "plansza:", ktora_plansza(event.pos))
            if ktora_plansza(event.pos) == "przeciwnik":
                _, x_przeciwnika, y = pozycje_plansz()
                self.wybrane_pole = wybierz_pole(event.pos, x_przeciwnika, y)
                print("wybrane pole:", self.wybrane_pole)
    def draw(self, surface):
        """Rysuje ramkę wokół wybranego pola."""
        if self.wybrane_pole is None:
            return
        wiersz, kolumna = self.wybrane_pole
        _, x_przeciwnika, y = pozycje_plansz()
        rozmiar = globalconfig.CELL_SIZE
        ramka = pygame.Rect(x_przeciwnika + kolumna * rozmiar,
                            y + wiersz * rozmiar,
                            rozmiar, rozmiar)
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