import pygame
from globalconfig import LENGTH, Field, STATE, CELL_SIZE


class Plansza:
    def __init__(self, x, y, rozmiar_pola=CELL_SIZE, pokazuj_statki=True):
        self.x = x
        self.y = y
        self.rozmiar_pola = rozmiar_pola
        self.pokazuj_statki = pokazuj_statki
        self.pola = [[Field(kolumna, wiersz) for kolumna in range(LENGTH)]
                     for wiersz in range(LENGTH)]
        self.zaznaczone = set()
        self.fleet = [4,3,3,2,2,2,1,1,1,1]
    def pole_z_myszy(self, pozycja):
        x, y = pozycja
        kolumna = (x - self.x) // self.rozmiar_pola
        wiersz = (y - self.y) // self.rozmiar_pola
        if 0 <= kolumna < LENGTH and 0 <= wiersz < LENGTH:
            return wiersz, kolumna
        return None

    def ustaw_stan(self, x, y, stan):
        self.pola[y][x].change_state(stan)
        self.zaznaczone.discard((y, x))

    def pobierz_stan(self, x, y):
        return self.pola[y][x].stan_pola

    def zaznacz(self, x, y):
        if not (0 <= x < LENGTH and 0 <= y < LENGTH):
            return False
        if (y, x) in self.zaznaczone:
            return False
        if self.pobierz_stan(x, y) in (STATE.HIT, STATE.MISS):
            return False
        self.zaznaczone.add((y, x))
        return True

    def wyczysc_zaznaczenia(self):
        self.zaznaczone.clear()

    def rysuj(self, ekran, font, font_naglowek, tytul):
        bok = LENGTH * self.rozmiar_pola
        naglowek = font_naglowek.render(tytul, True, (83, 30, 59))
        ekran.blit(naglowek, (self.x + (bok - naglowek.get_width()) // 2, self.y - 69))
        wskazane = self.pole_z_myszy(pygame.mouse.get_pos())

        for wiersz in range(LENGTH):
            for kolumna in range(LENGTH):
                stan = self.pobierz_stan(kolumna, wiersz)
                if stan == STATE.HIT:
                    kolor = (220, 55, 85)
                elif stan == STATE.MISS:
                    kolor = (157, 177, 200)
                elif stan == STATE.SHIP and self.pokazuj_statki:
                    kolor = (110, 108, 132)
                elif (wiersz, kolumna) in self.zaznaczone:
                    kolor = (255, 20, 140)
                elif wskazane == (wiersz, kolumna) and not self.pokazuj_statki:
                    kolor = (255, 100, 130)
                elif self.pokazuj_statki:
                    kolor = (250, 244, 249)
                else:
                    kolor = (255, 238, 243)

                prostokat = pygame.Rect(
                    self.x + kolumna * self.rozmiar_pola,
                    self.y + wiersz * self.rozmiar_pola,
                    self.rozmiar_pola,
                    self.rozmiar_pola,
                )
                pygame.draw.rect(ekran, kolor, prostokat)
                pygame.draw.rect(ekran, (167, 73, 110), prostokat, 1)

        for i in range(LENGTH):
            litera = font.render(chr(65 + i), True, (83, 30, 59))
            x = self.x + i * self.rozmiar_pola + (self.rozmiar_pola - litera.get_width()) // 2
            ekran.blit(litera, (x, self.y - 29))
            numer = font.render(str(i + 1), True, (83, 30, 59))
            y = self.y + i * self.rozmiar_pola + (self.rozmiar_pola - numer.get_height()) // 2
            ekran.blit(numer, (self.x - numer.get_width() - 8, y))
