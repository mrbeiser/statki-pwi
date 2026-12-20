"""pozycje plansz"""

from globalconfig import WIDTH, HEIGHT, LENGTH
from wybieranie_pol import ROZMIAR_POLA


def pozycje_plansz():
    """oblicza pozycje obu plansz"""
    bok = LENGTH * ROZMIAR_POLA
    x_gracza = 32
    x_przeciwnika = WIDTH - bok - 8
    y = 148

    if LENGTH <= 0 or ROZMIAR_POLA <= 0:
        raise ValueError("Rozmiary planszy i pola muszą być dodatnie")
    if x_przeciwnika - (x_gracza + bok) < 40:
        raise ValueError("Okno za wąskie na dwie plansze 10x10 z numeracją")
    if HEIGHT - (y + bok) < 80:
        raise ValueError("Okno za niskie na dwie plansze i komunikaty")
    return x_gracza, x_przeciwnika, y


def ktora_plansza(pozycja_myszy):
    """zwraca gracz przeciwnik lub none na podstawie kliknięcia"""
    from wybieranie_pol import wybierz_pole

    x_gracza, x_przeciwnika, y = pozycje_plansz()
    if wybierz_pole(pozycja_myszy, x_gracza, y) is not None:
        return "gracz"
    if wybierz_pole(pozycja_myszy, x_przeciwnika, y) is not None:
        return "przeciwnik"
    return None
