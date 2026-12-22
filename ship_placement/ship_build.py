from globalconfig import STATE
from surfaces.plansza import *
from ship_placement.ship_construction import ship_construction

# zasady budowania statkow(brak mozliwosci stawiania po ukosie)
# dzieki temu ze odolujemy sie do kazdego "klocka" osobno skos dziala dla kazdego z nich a wiec tez nie ma problemow z przerwa 1 bloku miedzy statkami
def build_ship(plansza: Plansza, x: int, y: int):
    maximum_length = 4
    if plansza.pobierz_stan(x, y) == STATE.SHIP:
        # https://www.youtube.com/watch?v=3TRHDvP6qtU
        if x < 9 and y < 9 and plansza.pobierz_stan(x + 1, y + 1) == STATE.SHIP:  # skos
            return False
        if x > 0 and y > 0 and plansza.pobierz_stan(x - 1, y - 1) == STATE.SHIP:
            return False
        if x < 9 and y > 0 and plansza.pobierz_stan(x + 1, y - 1) == STATE.SHIP:
            return False
        if x > 0 and y < 9 and plansza.pobierz_stan(x - 1, y + 1) == STATE.SHIP:
            return False
    count1, count2, _ = ship_construction(plansza, x, y)
    if count1 > maximum_length or count2 > maximum_length:
        return False
    return True
