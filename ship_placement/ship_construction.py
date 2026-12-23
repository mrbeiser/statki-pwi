from globalconfig import STATE
from surfaces.board import Board


# funkcja majaca za zadanie zliczenie dlugosci statku, pomocna tez przy odejmowaniu dlugosci
def ship_construction(board: Board, x0: int, y0: int) -> tuple[int, int, int]:
    x = x0
    y = y0
    x_length = 1
    old_length = board.cells[x0][y0].saved_length

    while x + 1 <= 9 and board.get_state(x + 1, y) == STATE.SHIP:  # prawo
        x_length += 1
        x += 1
        old_length = max(old_length, board.cells[x][y].saved_length)

    x = x0
    while x - 1 >= 0 and board.get_state(x - 1, y) == STATE.SHIP:  # lewo
        x_length += 1
        x -= 1
        old_length = max(old_length, board.cells[x][y].saved_length)

    x = x0
    y = y0
    y_length = 1

    while y + 1 <= 9 and board.get_state(x, y + 1) == STATE.SHIP:  # w dół
        y_length += 1
        y += 1
        old_length = max(old_length, board.cells[x][y].saved_length)

    y = y0
    while y - 1 >= 0 and board.get_state(x, y - 1) == STATE.SHIP:  # w górę
        y_length += 1
        y -= 1
        old_length = max(old_length, board.cells[x][y].saved_length)

    return x_length, y_length, old_length
