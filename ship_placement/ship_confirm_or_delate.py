from surfaces.plansza import *
from globalconfig import (
    STATE,
    FLEET
    )
from ship_placement.ship_construction import ship_construction


# WARUNEK ZE JESLI COFAMY STATEK TO WRACA ON DO FLOTY, ZAMIANA STATKU NP Z 2 NA 1 ALBO Z 1 NA 2
def ship_confirm(plansza: Plansza,x: int, y: int):
    count1, count2, previous_count = ship_construction(plansza, x,y)
    count = max(count1, count2)
    fleet = plansza.fleet
    # jesli sa takie same to nie zmieniamy nic
    if count == previous_count:
        return True
    available_fleet = list(fleet)
    if previous_count != 0:
        available_fleet.append(previous_count)
    if count not in FLEET or count not in available_fleet:
        return False
    available_fleet.remove(count)
    plansza.fleet[:] = sorted(available_fleet)
    for ship_x, ship_y in ship_delete(plansza, x, y):
        plansza.pola[ship_y][ship_x].saved_length = 0
    plansza.pola[y][x].saved_length = count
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
