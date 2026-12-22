from Ships_on_board.globalconfig import STATE
from surfaces.plansza import *
import ship_construction

# zasady budowania statkow(brak mozliwosci stawiania po ukosie)
# dzieki temu ze odolujemy sie do kazdego "klocka" osobno skos dziala dla kazdego z nich a wiec tez nie ma problemow z przerwa 1 bloku miedzy statkami
def build_ship(plansza, x0, y0):
    maximum_lenght = 4
    if plansza.pobierz_stan(x0, y0) == STATE.SHIP:
        if x0 < 9 and y0 < 9 and plansza.pobierz_stan(x + 1, y + 1) == STATE.SHIP:  # skos
            return False
        if x0 > 0 and y0 > 0 and plansza.pobierz_stan(x - 1, y - 1) == STATE.SHIP:
            return False
        if x0 < 9 and y0 > 0 and plansza.pobierz_stan(x + 1, y - 1) == STATE.SHIP:
            return False
        if x0 > 0 and y0 < 9 and plansza.pobierz_stan(x - 1, y + 1) == STATE.SHIP:
            return False
    count1, count2, previous_count = ship_construction(plansza, x0, y0)
    if count1 > maximum_lenght or count2 > maximum_lenght:
        return False
    return True
