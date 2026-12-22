import pygame

from scenes.scene import Scene
from globalconfig import WIDTH, HEIGHT
from surfaces.plansza import Plansza
from wybor_pol.czas_gry import (
    czas_rozgrywki,
    czy_mozna_zaznaczac,
    formatuj_czas,
    pozostale_sekundy,
)
from wybor_pol.uklad_plansz import pozycje_plansz
from wybor_pol.wybieranie_pol import nazwa_pola

LIMIT = 60  # sekundy na wybór pola
KOLOR_TEKSTU = (83, 30, 59)
KOLOR_TLA = (255, 192, 203)


class GameScene(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        lewa_x, prawa_x, start_y = pozycje_plansz()
        self.font = pygame.font.Font(None, 23)
        self.font_opis = pygame.font.Font(None, 26)
        self.font_zegar = pygame.font.Font(None, 27)
        self.font_tytul = pygame.font.Font(None, 36)

        self.moja = Plansza(lewa_x, start_y, pokazuj_statki=True)
        self.przeciwnik = Plansza(prawa_x, start_y, pokazuj_statki=False)
        self.start_gry = pygame.time.get_ticks()
        self.start_minuty = self.start_gry
        self.ostatnie_pole = None

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                from scenes.mainmenu import (
                    MainMenu,
                )  # lokalnie - unika importu kołowego

                self.manager.change(MainMenu(self.manager))
            elif event.key == pygame.K_r:
                self.przeciwnik.wyczysc_zaznaczenia()
                self.ostatnie_pole = None
                self.start_minuty = pygame.time.get_ticks()
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if czy_mozna_zaznaczac(self.start_minuty, pygame.time.get_ticks(), LIMIT):
                pole = self.przeciwnik.pole_z_myszy(event.pos)
                if pole is not None:
                    wiersz, kolumna = pole
                    if self.przeciwnik.zaznacz(kolumna, wiersz):
                        self.ostatnie_pole = pole
                        print("Pole:", nazwa_pola(pole))
                        # tutaj podłączyć strzał (lan.client / bot)

    def _napis(self, ekran, font, tekst, x, y, srodek=False, prawo=False):
        obraz = font.render(tekst, True, KOLOR_TEKSTU)
        if srodek:
            x -= obraz.get_width() // 2
        if prawo:
            x -= obraz.get_width()
        ekran.blit(obraz, (x, y))

    def draw(self, screen):
        teraz = pygame.time.get_ticks()
        pozostalo = pozostale_sekundy(self.start_minuty, teraz, LIMIT)
        koniec = not czy_mozna_zaznaczac(self.start_minuty, teraz, LIMIT)
        caly_czas = formatuj_czas(czas_rozgrywki(self.start_gry, teraz))

        screen.fill(KOLOR_TLA)
        self._napis(screen, self.font_zegar, f"Czas gry: {caly_czas}", 12, 14)
        self._napis(screen, self.font_tytul, "STATKI", WIDTH // 2, 12, srodek=True)
        self._napis(
            screen,
            self.font_zegar,
            "KONIEC CZASU!" if koniec else f"Na wybór: {pozostalo:02d} s",
            WIDTH - 12,
            14,
            prawo=True,
        )

        self.moja.rysuj(screen, self.font, self.font_opis, "TWOJA PLANSZA")
        self.przeciwnik.rysuj(screen, self.font, self.font_opis, "PLANSZA PRZECIWNIKA")

        liczba = len(self.przeciwnik.zaznaczone)
        if koniec:
            status = f"Koniec czasu | zaznaczono: {liczba}"
        elif self.ostatnie_pole is None:
            status = "Wybierz pole na prawej planszy"
        else:
            status = f"Pole: {nazwa_pola(self.ostatnie_pole)} | zaznaczono: {liczba}"
        self._napis(
            screen, self.font_opis, status, WIDTH // 2, HEIGHT - 78, srodek=True
        )
        self._napis(
            screen,
            self.font_opis,
            "R - nowa minuta | Esc - menu",
            WIDTH // 2,
            HEIGHT - 42,
            srodek=True,
        )
