from surfaces.plansza import *
from globalconfig import STATE
from Ships_on_board.ship_construction import *


# WARUNEK ZE JESLI COFAMY STATEK TO WRACA ON DO FLOTY, ZAMIANA STATKU NP Z 2 NA 1 ALBO Z 1 NA 2
def ship_confirm(self):
    count1, count2, previous_count = ship_construction(plansza, x0,y0)
    count = max(count1, count2)
    # jesli sa takie same to nie zmieniamy nic
    if count == previous_count:
        return True
    if count not in fleet:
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

def ship_delate(plansza, x0, y0):
    to_delate = [(x0, y0)]
    x = x0
    while x + 1 <= 9 and plansza.pobierz_stan(x+1, y0)== STATE.SHIP:
        x += 1
        to_delate.append((x,y0))
    x = x0
    while x - 1 >= 0 and plansza.pobierz_stan(x-1, y0)== STATE.SHIP:
        x -= 1
        to_delate.append((x,y0))
    y = y0
    while y + 1 <= 9 and plansza.pobierz_stan(x0, y+1)== STATE.SHIP:
        y += 1
        to_delate.append((x0,y))
    y = y0
    while y - 1 >= 0 and plansza.pobierz_stan(x0, y-1)== STATE.SHIP:
        y -= 1
        to_delate.append((x0,y))

    return to_delate
