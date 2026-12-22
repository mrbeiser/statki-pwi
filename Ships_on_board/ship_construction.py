from globalconfig import STATE
from surfaces.plansza import *


# funkcja majaca za zadanie zliczenie dlugosci statku, pomocna tez przy odejmowaniu dlugosci
def ship_construction(plansza: Plansza, x0: int, y0: int):
    x = x0
    y = y0
    x_length = 1
    old_length = plansza.pola[y0][x0].saved_length

    while x + 1 <= 9 and plansza.pobierz_stan(x + 1, y) == STATE.SHIP:  # prawo
        x_length += 1
        x += 1
        old_length = max(old_length, plansza.pola[y][x].saved_length)

    x = x0
    while x - 1 >= 0 and plansza.pobierz_stan(x - 1, y) == STATE.SHIP:  # lewo
        x_length += 1
        x -= 1
        old_length = max(old_length, plansza.pola[y][x].saved_length)

    x = x0
    y = y0
    y_length = 1

    while y + 1 <= 9 and plansza.pobierz_stan(x, y + 1) == STATE.SHIP:  # w dół
        y_length += 1
        y += 1
        old_length = max(old_length, plansza.pola[y][x].saved_length)

    y = y0
    while y - 1 >= 0 and plansza.pobierz_stan(x, y - 1) == STATE.SHIP:  # w górę
        y_length += 1
        y -= 1
        old_length = max(old_length, plansza.pola[y][x].saved_length)

    return x_length, y_length, old_length
