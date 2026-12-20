"""plansze i wybieranie pól myszką"""
import pygame
from pygame.locals import K_ESCAPE, K_r, KEYDOWN, MOUSEBUTTONDOWN, QUIT

import config
from czas_gry import (
    czas_rozgrywki,
    czy_mozna_zaznaczac,
    formatuj_czas,
    pozostale_sekundy,
)
from uklad_plansz import pozycje_plansz
from wybieranie_pol import nazwa_pola, wybierz_pole

SZEROKOSC = config.szerokosc
WYSOKOSC = config.wysokosc
LICZBA_POL = config.rozmiar_planszy
BOK_POLA = config.rozmiar_pola
LIMIT_CZASU = 60
LEWA_X, PRAWA_X, START_Y = pozycje_plansz()

# kolory plansz
KOLOR_TLA = (255, 192, 203)
KOLOR_POLA_GRACZA = (250, 244, 249)
KOLOR_POLA_PRZECIWNIKA = (255, 238, 243)
KOLOR_NAJECHANIA = (255, 100, 130)
KOLOR_WYBRANEGO = (255, 20, 140)
KOLOR_SIATKI = (167, 73, 110)
KOLOR_TEKSTU = (83, 30, 59)
KOLOR_KONIEC = (170, 15, 55)


class board_button:
    """pole planszy"""

    def __init__(self, button, start_x, klikalne):
        self.x, self.y = button
        self.marked = False
        self.klikalne = klikalne
        self.rect = pygame.Rect(
            start_x + self.x * BOK_POLA,
            START_Y + self.y * BOK_POLA,
            BOK_POLA,
            BOK_POLA,
        )

    def change_marked(self, event):
        """zaznacza pole po kliknięciu"""
        if not self.klikalne or event.type != MOUSEBUTTONDOWN or event.button != 1:
            return False
        if self.marked or not self.rect.collidepoint(event.pos):
            return False
        self.marked = True
        return True

    def mouse_pos(self):
        return self.klikalne and self.rect.collidepoint(pygame.mouse.get_pos())

    def draw(self, screen):
        if self.marked:
            kolor = KOLOR_WYBRANEGO
        elif self.mouse_pos():
            kolor = KOLOR_NAJECHANIA
        elif self.klikalne:
            kolor = KOLOR_POLA_PRZECIWNIKA
        else:
            kolor = KOLOR_POLA_GRACZA
        pygame.draw.rect(screen, kolor, self.rect)
        pygame.draw.rect(screen, KOLOR_SIATKI, self.rect, 1)


def przygotuj_pola(start_x, klikalne):
    return [
        board_button((kolumna, wiersz), start_x, klikalne)
        for wiersz in range(LICZBA_POL)
        for kolumna in range(LICZBA_POL)
    ]


pola_gracza = przygotuj_pola(LEWA_X, klikalne=False)
pola_przeciwnika = przygotuj_pola(PRAWA_X, klikalne=True)


def wyswietl_wysrodkowany(screen, tekst, font, y, kolor=KOLOR_TEKSTU):
    napis = font.render(tekst, True, kolor)
    screen.blit(napis, ((SZEROKOSC - napis.get_width()) // 2, y))


def rysuj_plansze(screen, font, start_x, pola, podpis, font_podpis):
    """rysuje siatkę i podpisy"""
    bok_planszy = LICZBA_POL * BOK_POLA
    naglowek = font_podpis.render(podpis, True, KOLOR_TEKSTU)
    screen.blit(naglowek, (start_x + (bok_planszy - naglowek.get_width()) // 2, 79))

    for pole in pola:
        pole.draw(screen)

    for kolumna in range(LICZBA_POL):
        litera = chr(ord("A") + kolumna)
        napis = font.render(litera, True, KOLOR_TEKSTU)
        x = start_x + kolumna * BOK_POLA + (BOK_POLA - napis.get_width()) // 2
        screen.blit(napis, (x, START_Y - 29))

    for wiersz in range(LICZBA_POL):
        napis = font.render(str(wiersz + 1), True, KOLOR_TEKSTU)
        x = start_x - napis.get_width() - 8
        y = START_Y + wiersz * BOK_POLA + (BOK_POLA - napis.get_height()) // 2
        screen.blit(napis, (x, y))


def klikniecie_w_plansze(event):
    """zwraca nowe pole z prawej planszy albo none"""
    if event.type != MOUSEBUTTONDOWN or event.button != 1:
        return None
    pole = wybierz_pole(event.pos, PRAWA_X, START_Y)
    if pole is None:
        return None
    wiersz, kolumna = pole
    przycisk = pola_przeciwnika[wiersz * LICZBA_POL + kolumna]
    return pole if przycisk.change_marked(event) else None


def wyczysc_zaznaczenie():
    """czyści zaznaczone pola"""
    for pole in pola_przeciwnika:
        pole.marked = False


def main():
    pygame.init()
    screen = pygame.display.set_mode((SZEROKOSC, WYSOKOSC))
    pygame.display.set_caption("Statki – plansza gracza i przeciwnika")

    font = pygame.font.Font(None, 23)
    font_opis = pygame.font.Font(None, 26)
    font_zegar = pygame.font.Font(None, 27)
    font_tytul = pygame.font.Font(None, 36)
    zegar_klatek = pygame.time.Clock()

    start_rozgrywki = pygame.time.get_ticks()
    start_minuty = start_rozgrywki
    ostatnie_pole = None
    pokazano_koniec = False
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == QUIT:
                running = False
            elif event.type == KEYDOWN:
                if event.key == K_ESCAPE:
                    running = False
                elif event.key == K_r:
                    wyczysc_zaznaczenie()
                    ostatnie_pole = None
                    start_minuty = pygame.time.get_ticks()
                    pokazano_koniec = False
                    print("Reset wyboru.")
            elif event.type == MOUSEBUTTONDOWN:
                if not czy_mozna_zaznaczac(
                    start_minuty, pygame.time.get_ticks(), LIMIT_CZASU
                ):
                    continue
                pole = klikniecie_w_plansze(event)
                if pole is not None:
                    ostatnie_pole = pole
                    wiersz, kolumna = pole
                    print(f"Pole: {nazwa_pola(pole)} ({wiersz}, {kolumna})")
                    # tutaj podłączyć strzał

        teraz = pygame.time.get_ticks()
        pozostalo = pozostale_sekundy(start_minuty, teraz, LIMIT_CZASU)
        koniec_czasu = not czy_mozna_zaznaczac(start_minuty, teraz, LIMIT_CZASU)
        if koniec_czasu and not pokazano_koniec:
            print("Koniec czasu.")
            pokazano_koniec = True

        screen.fill(KOLOR_TLA)

        # zegary
        czas_ogolny = formatuj_czas(czas_rozgrywki(start_rozgrywki, teraz))
        opis_gry = font_zegar.render(f"Czas gry: {czas_ogolny}", True, KOLOR_TEKSTU)
        screen.blit(opis_gry, (12, 14))

        wyswietl_wysrodkowany(screen, "STATKI", font_tytul, 12)

        napis_limitu = (
            f"Na wybór: {pozostalo:02d} s" if not koniec_czasu else "KONIEC CZASU!"
        )
        kolor_limitu = KOLOR_TEKSTU if not koniec_czasu else KOLOR_KONIEC
        limit_img = font_zegar.render(napis_limitu, True, kolor_limitu)
        screen.blit(limit_img, (SZEROKOSC - limit_img.get_width() - 12, 14))

        rysuj_plansze(screen, font, LEWA_X, pola_gracza, "TWOJA PLANSZA", font_opis)
        rysuj_plansze(
            screen, font, PRAWA_X, pola_przeciwnika, "PLANSZA PRZECIWNIKA", font_opis
        )

        zaznaczone = sum(pole.marked for pole in pola_przeciwnika)
        if koniec_czasu:
            status = f"Koniec czasu. Zaznaczono: {zaznaczone}. R - od nowa"
        elif ostatnie_pole is None:
            status = "Wybierz pole na prawej planszy"
        else:
            status = f"Pole: {nazwa_pola(ostatnie_pole)} | zaznaczono: {zaznaczone}"
        wyswietl_wysrodkowany(screen, status, font_opis, 522)
        wyswietl_wysrodkowany(
            screen, "R - nowa minuta | Esc - wyjście", font_opis, 556
        )

        pygame.display.flip()
        zegar_klatek.tick(60)

    pygame.quit()


if __name__ == "__main__":
    main()
