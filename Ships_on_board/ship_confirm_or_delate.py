from surfaces.plansza import *
from globalconfig import (
    STATE,
    FLEET
    )
from Ships_on_board.ship_construction import *


# WARUNEK ZE JESLI COFAMY STATEK TO WRACA ON DO FLOTY, ZAMIANA STATKU NP Z 2 NA 1 ALBO Z 1 NA 2
def ship_confirm(plansza: Plansza,x: int, y: int):
    count1, count2, previous_count = ship_construction(plansza, x,y)
    count = max(count1, count2)
    fleet = plansza.fleet
    # jesli sa takie same to nie zmieniamy nic
    if count == previous_count:
        return True
    if count not in FLEET:
        return False
    if previous_count != 0:
        fleet.append(previous_count)
    if previous_count > count:
        fleet.append(previous_count)
    fleet.remove(count)
    plansza.pola[y][x].saved_length += count
    fleet.sort()
    return True


# system usuwania statku, niezgodnego/ wykorzystanego z floty

def ship_delete(plansza: Plansza, x: int, y: int):
    to_delete = [(x, y)]

    # Sprawdzamy kolejne pola w prawo
    current_x = x
    while current_x + 1 <= 9 and plansza.pobierz_stan(current_x + 1, y) == STATE.SHIP:
        current_x += 1
        to_delete.append((current_x, y))

    # Sprawdzamy kolejne pola w lewo
    current_x = x
    while current_x - 1 >= 0 and plansza.pobierz_stan(current_x - 1, y) == STATE.SHIP:
        current_x -= 1
        to_delete.append((current_x, y))

    # Sprawdzamy kolejne pola w dół
    current_y = y
    while current_y + 1 <= 9 and plansza.pobierz_stan(x, current_y + 1) == STATE.SHIP:
        current_y += 1
        to_delete.append((x, current_y))

    # Sprawdzamy kolejne pola w górę
    current_y = y
    while current_y - 1 >= 0 and plansza.pobierz_stan(x, current_y - 1) == STATE.SHIP:
        current_y -= 1
        to_delete.append((x, current_y))

    return to_delete
