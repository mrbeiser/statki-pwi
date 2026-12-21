import unittest
from wybor_pol.czas_gry import (
    czas_rozgrywki, formatuj_czas, pozostale_sekundy, czy_mozna_zaznaczac
)


class TestCzasGry(unittest.TestCase):
    def test_poczatek(self):
        self.assertEqual(pozostale_sekundy(1000, 1000), 60)
        self.assertTrue(czy_mozna_zaznaczac(1000, 1000))

    def test_prawie_minuta(self):
        self.assertEqual(pozostale_sekundy(1000, 60999), 1)
        self.assertTrue(czy_mozna_zaznaczac(1000, 60999))

    def test_dokladnie_minuta(self):
        self.assertEqual(pozostale_sekundy(1000, 61000), 0)
        self.assertFalse(czy_mozna_zaznaczac(1000, 61000))

    def test_po_czasie(self):
        self.assertEqual(pozostale_sekundy(1000, 81000), 0)
        self.assertFalse(czy_mozna_zaznaczac(1000, 81000))

    def test_reset(self):
        self.assertFalse(czy_mozna_zaznaczac(1000, 61000))
        self.assertTrue(czy_mozna_zaznaczac(61000, 61000))
        self.assertEqual(pozostale_sekundy(61000, 61000), 60)

    def test_czas_ogolny_rosnie(self):
        self.assertEqual(czas_rozgrywki(1000, 1000), 0)
        self.assertEqual(czas_rozgrywki(1000, 61999), 60)
        self.assertEqual(czas_rozgrywki(1000, 126000), 125)

    def test_nowa_minuta_nie_resetuje_czasu_ogolnego(self):
        # po 65 sekundach resetujemy minutę całkowity czas nadal wynosi 65
        self.assertEqual(czas_rozgrywki(1000, 66000), 65)
        self.assertEqual(pozostale_sekundy(66000, 66000), 60)
        self.assertEqual(czas_rozgrywki(1000, 67000), 66)
        self.assertEqual(pozostale_sekundy(66000, 67000), 59)

    def test_format_licznika(self):
        self.assertEqual(formatuj_czas(0), "00:00")
        self.assertEqual(formatuj_czas(65), "01:05")
        self.assertEqual(formatuj_czas(3600), "01:00:00")
        self.assertEqual(formatuj_czas(3661), "01:01:01")


if __name__ == '__main__':
    unittest.main()
