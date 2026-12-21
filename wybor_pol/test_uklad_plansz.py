"""testy plansz"""
import unittest
import globalconfig
from wybor_pol.uklad_plansz import pozycje_plansz, ktora_plansza
from wybor_pol.wybieranie_pol import wybierz_pole


class TestUkladPlansz(unittest.TestCase):
    def test_dwie_plansze_sie_mieszcza(self):
        lewa_x, prawa_x, y = pozycje_plansz()
        bok = globalconfig.LENGTH * globalconfig.CELL_SIZE
        self.assertGreaterEqual(lewa_x, 30)
        self.assertGreaterEqual(prawa_x - (lewa_x + bok), 40)
        self.assertLessEqual(prawa_x + bok, globalconfig.WIDTH)
        self.assertLessEqual(y + bok, globalconfig.HEIGHT - 80)

    def test_lewa_to_plansza_gracza(self):
        lewa_x, prawa_x, y = pozycje_plansz()
        self.assertEqual(ktora_plansza((lewa_x, y)), "gracz")
        self.assertEqual(ktora_plansza((prawa_x, y)), "przeciwnik")

    def test_klikniecie_pomiedzy_planszami(self):
        lewa_x, prawa_x, y = pozycje_plansz()
        bok = globalconfig.LENGTH * globalconfig.CELL_SIZE
        self.assertIsNone(ktora_plansza((lewa_x + bok + 2, y + 100)))

    def test_klikniecie_d5_na_planszy_przeciwnika(self):
        _, prawa_x, y = pozycje_plansz()
        rozmiar = globalconfig.CELL_SIZE
        pos = (prawa_x + 3*rozmiar + 5, y + 4*rozmiar + 5)
        self.assertEqual(wybierz_pole(pos, prawa_x, y), (4, 3))
        self.assertEqual(ktora_plansza(pos), "przeciwnik")

    def test_klikniecie_poza_oknem(self):
        self.assertIsNone(ktora_plansza((-10, -10)))


if __name__ == '__main__':
    unittest.main()
