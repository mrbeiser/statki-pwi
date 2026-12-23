from globalconfig import STATE
from ship_placement.ship_construction import ship_construction
from surfaces.board import Board


# zasady budowania statkow(brak mozliwosci stawiania po ukosie)
# dzieki temu ze odolujemy sie do kazdego "klocka" osobno skos dziala dla kazdego z nich a wiec tez nie ma problemow z przerwa 1 bloku miedzy statkami
def build_ship(board: Board, x: int, y: int) -> bool:
    maximum_length = 4
    if board.get_state(x, y) == STATE.SHIP:
        # https://www.youtube.com/watch?v=3TRHDvP6qtU
        if x < 9 and y < 9 and board.get_state(x + 1, y + 1) == STATE.SHIP:  # skos
            return False
        if x > 0 and y > 0 and board.get_state(x - 1, y - 1) == STATE.SHIP:
            return False
        if x < 9 and y > 0 and board.get_state(x + 1, y - 1) == STATE.SHIP:
            return False
        if x > 0 and y < 9 and board.get_state(x - 1, y + 1) == STATE.SHIP:
            return False
    count1, count2, _ = ship_construction(board, x, y)
    if count1 > maximum_length or count2 > maximum_length:
        return False
    return True
