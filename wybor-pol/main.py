from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame
from globalconfig import WIDTH, HEIGHT
from plansza import Plansza
from czas_gry import czas_rozgrywki, czy_mozna_zaznaczac, formatuj_czas, pozostale_sekundy
from uklad_plansz import pozycje_plansz
from wybieranie_pol import nazwa_pola

lewa_x, prawa_x, start_y = pozycje_plansz()
limit = 60


def napis(ekran, font, tekst, x, y, srodek=False, prawo=False):
    obraz = font.render(tekst, True, (83, 30, 59))
    if srodek:
        x -= obraz.get_width() // 2
    if prawo:
        x -= obraz.get_width()
    ekran.blit(obraz, (x, y))


def main():
    pygame.init()
    ekran = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption('Statki')
    font = pygame.font.Font(None, 23)
    font_opis = pygame.font.Font(None, 26)
    font_zegar = pygame.font.Font(None, 27)
    font_tytul = pygame.font.Font(None, 36)
    zegar = pygame.time.Clock()

    moja = Plansza(lewa_x, start_y, pokazuj_statki=True)
    przeciwnik = Plansza(prawa_x, start_y, pokazuj_statki=False)
    start_gry = pygame.time.get_ticks()
    start_minuty = start_gry
    ostatnie_pole = None
    running = True

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False
                elif event.key == pygame.K_r:
                    przeciwnik.wyczysc_zaznaczenia()
                    ostatnie_pole = None
                    start_minuty = pygame.time.get_ticks()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if czy_mozna_zaznaczac(start_minuty, pygame.time.get_ticks(), limit):
                    pole = przeciwnik.pole_z_myszy(event.pos)
                    if pole is not None:
                        wiersz, kolumna = pole
                        if przeciwnik.zaznacz(kolumna, wiersz):
                            ostatnie_pole = pole
                            print('Pole:', nazwa_pola(pole))
                            # tutaj podłączyć strzał

        teraz = pygame.time.get_ticks()
        pozostalo = pozostale_sekundy(start_minuty, teraz, limit)
        koniec = not czy_mozna_zaznaczac(start_minuty, teraz, limit)
        caly_czas = formatuj_czas(czas_rozgrywki(start_gry, teraz))

        ekran.fill((255, 192, 203))
        napis(ekran, font_zegar, f'Czas gry: {caly_czas}', 12, 14)
        napis(ekran, font_tytul, 'STATKI', WIDTH // 2, 12, srodek=True)
        napis(ekran, font_zegar,
              'KONIEC CZASU!' if koniec else f'Na wybór: {pozostalo:02d} s',
              WIDTH - 12, 14, prawo=True)

        moja.rysuj(ekran, font, font_opis, 'TWOJA PLANSZA')
        przeciwnik.rysuj(ekran, font, font_opis, 'PLANSZA PRZECIWNIKA')

        liczba = len(przeciwnik.zaznaczone)
        if koniec:
            status = f'Koniec czasu | zaznaczono: {liczba}'
        elif ostatnie_pole is None:
            status = 'Wybierz pole na prawej planszy'
        else:
            status = f'Pole: {nazwa_pola(ostatnie_pole)} | zaznaczono: {liczba}'
        napis(ekran, font_opis, status, WIDTH // 2, HEIGHT - 78, srodek=True)
        napis(ekran, font_opis, 'R - nowa minuta | Esc - wyjście',
              WIDTH // 2, HEIGHT - 42, srodek=True)
        pygame.display.flip()
        zegar.tick(60)

    pygame.quit()


if __name__ == '__main__':
    main()
