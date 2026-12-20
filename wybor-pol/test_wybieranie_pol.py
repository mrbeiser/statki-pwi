"""testy wybierania pól"""
import unittest
import config
from wybieranie_pol import wybierz_pole, nazwa_pola


class TestWybieraniePol(unittest.TestCase):
    X = (config.szerokosc - config.rozmiar_planszy * config.rozmiar_pola) // 2
    Y = (config.wysokosc - config.rozmiar_planszy * config.rozmiar_pola) // 2

    def test_lewy_gorny_rog(self):
        self.assertEqual(wybierz_pole((self.X, self.Y), self.X, self.Y), (0, 0))

    def test_prawy_dolny_rog(self):
        bok = config.rozmiar_planszy * config.rozmiar_pola
        self.assertEqual(wybierz_pole((self.X+bok-1, self.Y+bok-1), self.X, self.Y), (9, 9))

    def test_d5(self):
        x = self.X + 3*config.rozmiar_pola + 4
        y = self.Y + 4*config.rozmiar_pola + 6
        self.assertEqual(wybierz_pole((x, y), self.X, self.Y), (4, 3))
        self.assertEqual(nazwa_pola((4, 3)), "D5")

    def test_granica_pol(self):
        x = self.X + config.rozmiar_pola
        y = self.Y + config.rozmiar_pola
        self.assertEqual(wybierz_pole((x, y), self.X, self.Y), (1, 1))

    def test_klikniecie_poza_lewa_strona(self):
        self.assertIsNone(wybierz_pole((self.X-1, self.Y+100), self.X, self.Y))

    def test_klikniecie_poza_gora(self):
        self.assertIsNone(wybierz_pole((self.X+100, self.Y-1), self.X, self.Y))

    def test_klikniecie_poza_prawa_strona(self):
        self.assertIsNone(wybierz_pole((self.X+360, self.Y+100), self.X, self.Y))

    def test_klikniecie_poza_dolem(self):
        self.assertIsNone(wybierz_pole((self.X+100, self.Y+360), self.X, self.Y))

    def test_format_nazwy(self):
        self.assertEqual(nazwa_pola((0, 0)), "A1")
        self.assertEqual(nazwa_pola((9, 9)), "J10")

    def test_nazwa_poza_plansza(self):
        with self.assertRaises(ValueError):
            nazwa_pola((10, 0))


if __name__ == '__main__':
    unittest.main()
