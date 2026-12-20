"""wybieranie pól na planszy"""

import config


def wybierz_pole(pozycja_myszy, x_planszy, y_planszy):
    """zwróć wiersz kolumna od 0 lub none gdy kliknięto poza planszą"""
    x, y = pozycja_myszy
    rozmiar = config.rozmiar_pola
    liczba_pol = config.rozmiar_planszy
    if rozmiar <= 0 or liczba_pol <= 0:
        raise ValueError("Niepoprawny rozmiar pola lub planszy w config.py")

    x_wzgledne = x - x_planszy
    y_wzgledne = y - y_planszy
    bok = rozmiar * liczba_pol
    if not (0 <= x_wzgledne < bok and 0 <= y_wzgledne < bok):
        return None

    kolumna = int(x_wzgledne // rozmiar)
    wiersz = int(y_wzgledne // rozmiar)
    return wiersz, kolumna


def nazwa_pola(pole):
    """przykład 4 3 d5"""
    if pole is None:
        return "poza planszą"
    wiersz, kolumna = pole
    if not (0 <= wiersz < config.rozmiar_planszy and
            0 <= kolumna < config.rozmiar_planszy):
        raise ValueError("Pole poza planszą")
    return f"{chr(ord('A') + kolumna)}{wiersz + 1}"
