from surfaces.board import Board
from globalconfig import (
    STATE,
    FLEET
    )
from ship_placement.ship_construction import ship_construction


# WARUNEK ZE JESLI COFAMY STATEK TO WRACA ON DO FLOTY, ZAMIANA STATKU NP Z 2 NA 1 ALBO Z 1 NA 2
def ship_confirm(board: Board, x: int, y: int) -> bool:
    count1, count2, previous_count = ship_construction(board, x,y)
    count = max(count1, count2)
    fleet = board.fleet
    # jesli sa takie same to nie zmieniamy nic
    if count == previous_count:
        return True
    available_fleet = list(fleet)
    if previous_count != 0:
        available_fleet.append(previous_count)
    if count not in FLEET or count not in available_fleet:
        return False
    available_fleet.remove(count)
    board.fleet[:] = sorted(available_fleet)
    for ship_x, ship_y in ship_delete(board, x, y):
        board.cells[ship_x][ship_y].saved_length = 0
    board.cells[x][y].saved_length = count
    return True


# system usuwania statku, niezgodnego/ wykorzystanego z floty

def ship_delete(board: Board, x: int, y: int) -> list[tuple[int, int]]:
    to_delete: list[tuple[int, int]] = [(x, y)]

    # Sprawdzamy kolejne pola w prawo
    current_x = x
    while current_x + 1 <= 9 and board.get_state(current_x + 1, y) == STATE.SHIP:
        current_x += 1
        to_delete.append((current_x, y))

    # Sprawdzamy kolejne pola w lewo
    current_x = x
    while current_x - 1 >= 0 and board.get_state(current_x - 1, y) == STATE.SHIP:
        current_x -= 1
        to_delete.append((current_x, y))

    # Sprawdzamy kolejne pola w dół
    current_y = y
    while current_y + 1 <= 9 and board.get_state(x, current_y + 1) == STATE.SHIP:
        current_y += 1
        to_delete.append((x, current_y))

    # Sprawdzamy kolejne pola w górę
    current_y = y
    while current_y - 1 >= 0 and board.get_state(x, current_y - 1) == STATE.SHIP:
        current_y -= 1
        to_delete.append((x, current_y))

    return to_delete
