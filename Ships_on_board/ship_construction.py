from Ships_on_board.globalconfig import STATE
from surfaces.plansza import *


# funkcja majaca za zadanie zliczenie dlugosci statku, pomocna tez przy odejmowaniu dlugosci
def ship_construction(plansza, x0, y0):
    x = x0
    y = y0
    count1 = 1
    previous_count = plansza.pola[y0][x0].saved_length  # wazne! pozwala nam badac dlugosc statkow w kazdym miejscu
    while x + 1 <= 9 and plansza.pobierz_stan(x + 1, y) == STATE.SHIP:  # prawo
        count1 += 1
        x += 1
        previous_count = max(previous_count, plansza.pola[y][x].saved_length)
        # wybiera maksymala wartosc aby nie zgubic starej dlugosci statku w przypadku dostawienia nowych pol
    x = x0
    while x - 1 >= 0 and plansza.pobierz_stan(x - 1, y) == STATE.SHIP:  # lewo
        count1 += 1
        x -= 1
        previous_count = max(previous_count, plansza.pola[y][x].saved_length)
    x = x0
    y = y0
    count2 = 1
    while y + 1 <= 9 and plansza.pobierz_stan(x, y + 1) == STATE.SHIP:  # w dół
        count2 += 1
        y += 1
        previous_count = max(previous_count, plansza.pola[y][x].saved_length)
    y = y0
    while y - 1 >= 0 and plansza.pobierz_stan(x, y - 1) == STATE.SHIP:  # w górę
        count2 += 1
        y -= 1
        previous_count = max(previous_count, plansza.pola[y][x].saved_length)
    return count1, count2, previous_count
