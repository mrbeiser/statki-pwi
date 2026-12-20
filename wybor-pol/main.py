import pygame
import config
from czas_gry import czas_rozgrywki, czy_mozna_zaznaczac, formatuj_czas, pozostale_sekundy
from uklad_plansz import pozycje_plansz
from wybieranie_pol import wybierz_pole, nazwa_pola

szerokosc = config.szerokosc
wysokosc = config.wysokosc
liczba_pol = config.rozmiar_planszy
rozmiar_pola = config.rozmiar_pola
lewa_x, prawa_x, start_y = pozycje_plansz()
limit = 60

rozowy = (255, 192, 203)
jasny = (255, 238, 243)
kolor_gracza = (250, 244, 249)
najechanie = (255, 100, 130)
zaznaczenie = (255, 20, 140)
siatka = (167, 73, 110)
tekst = (83, 30, 59)


class board_button:
    def __init__(self, x, y, start_x, klikalne):
        self.marked = False
        self.klikalne = klikalne
        self.rect = pygame.Rect(
            start_x + x * rozmiar_pola,
            start_y + y * rozmiar_pola,
            rozmiar_pola,
            rozmiar_pola,
        )

    def draw(self, screen):
        if self.marked:
            kolor = zaznaczenie
        elif self.klikalne and self.rect.collidepoint(pygame.mouse.get_pos()):
            kolor = najechanie
        elif self.klikalne:
            kolor = jasny
        else:
            kolor = kolor_gracza
        pygame.draw.rect(screen, kolor, self.rect)
        pygame.draw.rect(screen, siatka, self.rect, 1)


# pola obu plansz
def stworz_pola(start_x, klikalne):
    return [
        board_button(x, y, start_x, klikalne)
        for y in range(liczba_pol)
        for x in range(liczba_pol)
    ]


pola_gracza = stworz_pola(lewa_x, False)
pola_przeciwnika = stworz_pola(prawa_x, True)


def napis(screen, font, tresc, x, y, srodek=False, prawo=False, kolor=tekst):
    obraz = font.render(tresc, True, kolor)
    if srodek:
        x -= obraz.get_width() // 2
    if prawo:
        x -= obraz.get_width()
    screen.blit(obraz, (x, y))


def rysuj_plansze(screen, pola, x, nazwa, font, font_opis):
    napis(screen, font_opis, nazwa, x + liczba_pol * rozmiar_pola // 2, 79, True)
    for pole in pola:
        pole.draw(screen)

    for i in range(liczba_pol):
        px = x + i * rozmiar_pola + rozmiar_pola // 2
        py = start_y + i * rozmiar_pola + 8
        napis(screen, font, chr(65 + i), px, start_y - 29, True)
        napis(screen, font, str(i + 1), x - 24, py)


def main():
    pygame.init()
    screen = pygame.display.set_mode((szerokosc, wysokosc))
    pygame.display.set_caption('Statki')
    font = pygame.font.Font(None, 23)
    font_opis = pygame.font.Font(None, 26)
    font_zegar = pygame.font.Font(None, 27)
    font_tytul = pygame.font.Font(None, 36)
    zegar = pygame.time.Clock()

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
                    for pole in pola_przeciwnika:
                        pole.marked = False
                    ostatnie_pole = None
                    start_minuty = pygame.time.get_ticks()
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if czy_mozna_zaznaczac(start_minuty, pygame.time.get_ticks(), limit):
                    pole = wybierz_pole(event.pos, prawa_x, start_y)
                    if pole is not None:
                        wiersz, kolumna = pole
                        przycisk = pola_przeciwnika[wiersz * liczba_pol + kolumna]
                        if not przycisk.marked:
                            przycisk.marked = True
                            ostatnie_pole = pole
                            print('Pole:', nazwa_pola(pole))
                            # tutaj podłączyć strzał

        teraz = pygame.time.get_ticks()
        pozostalo = pozostale_sekundy(start_minuty, teraz, limit)
        koniec = not czy_mozna_zaznaczac(start_minuty, teraz, limit)
        caly_czas = formatuj_czas(czas_rozgrywki(start_gry, teraz))

        screen.fill(rozowy)
        napis(screen, font_zegar, f'Czas gry: {caly_czas}', 12, 14)
        napis(screen, font_tytul, 'STATKI', szerokosc // 2, 12, True)
        napis(screen, font_zegar,
              'KONIEC CZASU!' if koniec else f'Na wybór: {pozostalo:02d} s',
              szerokosc - 12, 14, prawo=True,
              kolor=(170, 15, 55) if koniec else tekst)

        rysuj_plansze(screen, pola_gracza, lewa_x, 'TWOJA PLANSZA', font, font_opis)
        rysuj_plansze(screen, pola_przeciwnika, prawa_x, 'PLANSZA PRZECIWNIKA', font, font_opis)

        zaznaczone = sum(pole.marked for pole in pola_przeciwnika)
        if koniec:
            status = f'Koniec czasu | zaznaczono: {zaznaczone}'
        elif ostatnie_pole is None:
            status = 'Wybierz pole na prawej planszy'
        else:
            status = f'Pole: {nazwa_pola(ostatnie_pole)} | zaznaczono: {zaznaczone}'
        napis(screen, font_opis, status, szerokosc // 2, 522, True)
        napis(screen, font_opis, 'R - nowa minuta | Esc - wyjście', szerokosc // 2, 556, True)

        pygame.display.flip()
        zegar.tick(60)

    pygame.quit()


if __name__ == '__main__':
    main()
