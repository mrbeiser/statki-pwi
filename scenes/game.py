import pygame

from ship_placement.main_loop import ShipPlacement
from scenes.scene import Scene
from globalconfig import WIDTH, HEIGHT, STATE, SHOT_KILL, SHOT_MISS, SHOT_HIT, SHOT_WRONG
from surfaces.board import Board
from select_cell.czas_gry import (
    game_time,
    can_select,
    format_time,
    seconds_left,
)
from select_cell.uklad_plansz import boards_positions
from select_cell.wybieranie_pol import cell_name
from attack.attack import ChooseCell
from attack.confirm_button import create_confirm_button
from attack.shot import shot, is_still_shooting, are_all_sunk

LIMIT = 60  # sekundy na wybór pola
KOLOR_TEKSTU = (83, 30, 59)
KOLOR_TLA = (255, 192, 203)


class GameScene(Scene):
    def __init__(self, manager):
        super().__init__(manager)
        lewa_x, prawa_x, start_y = boards_positions()
        self.font = pygame.font.Font(None, 23)
        self.font_opis = pygame.font.Font(None, 26)
        self.font_zegar = pygame.font.Font(None, 27)
        self.font_tytul = pygame.font.Font(None, 36)

        self.moja = Board(lewa_x, start_y, show_ships=True)
        self.przeciwnik = Board(prawa_x, start_y, show_ships=False)
        self.start_gry = pygame.time.get_ticks()
        self.start_minuty = self.start_gry
        self.ostatnie_pole = None
        self.koniec_gry = False

        self.wybor = ChooseCell(self.przeciwnik)
        self.przycisk = create_confirm_button(self.strzel)
        self.placement = ShipPlacement(self.moja, self.font, self.font_opis)
        self.ships_placed = False
        # TYMCZASOWO do testów – usunąć, gdy będzie ustawianie statków
        for kolumna in range(3):
            self.przeciwnik.set_state(kolumna, 2, STATE.SHIP)  # statek A3–C3
        self.przeciwnik.set_state(5, 6, STATE.SHIP)            # statek F7

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            from scenes.mainmenu import (
                MainMenu,
            )  # lokalnie - unika importu kołowego

            self.manager.change(MainMenu(self.manager))
            return

        if not self.ships_placed:
            self.placement.handle_event(event)
            if not self.moja.fleet and self.placement.find_unconfirmed() is None:
                self.zacznij_strzelanie()
            return

        if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
            self.przeciwnik.clear_selection()
            self.ostatnie_pole = None
            self.wybor.clear()
            self.start_minuty = pygame.time.get_ticks()

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            if not self.koniec_gry and can_select(
                    self.start_minuty, pygame.time.get_ticks(), LIMIT
            ):
                self.wybor.handle_event(event)
                if self.wybor.message == SHOT_WRONG:
                    self.notify.error("Błąd!", SHOT_WRONG)
                    self.wybor.clear()

        self.przycisk.handle_event(event)

    def zacznij_strzelanie(self):
        self.ships_placed = True
        self.start_gry = pygame.time.get_ticks()
        self.start_minuty = self.start_gry

    def strzel(self):
        if self.koniec_gry:
            return
        if not can_select(self.start_minuty, pygame.time.get_ticks(), LIMIT):
            return
        pole = self.wybor.confirm()
        if pole is None:
            self.notify.warning("Zaczekaj", "Najpierw wybierz pole!")
            return

        wiersz, kolumna = pole
        komunikat = shot(self.przeciwnik, wiersz, kolumna)
        if komunikat == SHOT_KILL and are_all_sunk(self.przeciwnik):
            self.notify.success("WYGRANA!", "Wszystkie statki zatopione!")
            self.koniec_gry = True
        elif komunikat == SHOT_HIT:
            self.notify.success("Trafiony!", "Trafiłeś w statek przeciwnika!")

        elif komunikat == SHOT_KILL:
            self.notify.success("Zatopiony!", "Zatopiłeś statek przeciwnika!")

        elif komunikat == SHOT_MISS:
            self.notify.warning("Pudło!", "Nie trafiłeś w statek.")
        self.ostatnie_pole = pole
        print("Strzał:", cell_name(pole), "->", komunikat)


    def _napis(self, ekran, font, tekst, x, y, srodek=False, prawo=False):
        obraz = font.render(tekst, True, KOLOR_TEKSTU)
        if srodek:
            x -= obraz.get_width() // 2
        if prawo:
            x -= obraz.get_width()
        ekran.blit(obraz, (x, y))

    def draw(self, screen):
        if not self.ships_placed:
            self.draw_ustawianie(screen)
            return
        teraz = pygame.time.get_ticks()
        pozostalo = seconds_left(self.start_minuty, teraz, LIMIT)
        koniec = not can_select(self.start_minuty, teraz, LIMIT)
        caly_czas = format_time(game_time(self.start_gry, teraz))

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

        self.moja.draw(screen, self.font, self.font_opis, "TWOJA PLANSZA")
        self.przeciwnik.draw(screen, self.font, self.font_opis, "PLANSZA PRZECIWNIKA")

        self.wybor.draw(screen)
        self.przycisk.draw(screen)

        if self.wybor.message:
            self._napis(screen, self.font_tytul, self.wybor.message,
                        WIDTH // 2, 640, srodek=True)

        if koniec:
            status = "Koniec czasu"
        elif self.ostatnie_pole is None:
            status = "Wybierz pole na prawej planszy"
        else:
            status = f"Ostatni strzał: {cell_name(self.ostatnie_pole)}"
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

    def draw_ustawianie(self, screen):
        screen.fill(KOLOR_TLA)
        self._napis(screen, self.font_tytul, "USTAW STATKI", WIDTH // 2, 12, srodek=True)
        self.moja.draw(screen, self.font, self.font_opis, "TWOJA PLANSZA")
        self.przeciwnik.draw(screen, self.font, self.font_opis, "PLANSZA PRZECIWNIKA")
        self._napis(screen, self.font_tytul, self.placement.text, WIDTH // 2, 640, srodek=True)
        self._napis(
            screen,
            self.font_opis,
            "Lewy - dodaj | Prawy - usuń | Enter - zatwierdź | Esc - menu",
            WIDTH // 2,
            HEIGHT - 42,
            srodek=True,
        )
