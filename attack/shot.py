from globalconfig import LENGTH, SHOT_HIT, SHOT_KILL, SHOT_MISS, SHOT_WRONG, STATE
from surfaces.board import Board


def get_ship_cells(board: Board, x: int, y: int) -> list[tuple[int, int]]:
    """Zwraca listę pól (wiersz, kolumna) statku, do którego należy to pole."""
    ship = []
    pos_to_check = [(x, y)]
    visited: set[tuple[int, int]] = set()
    while pos_to_check:
        first_coordinate, second_coordinate = pos_to_check.pop()
        if (first_coordinate, second_coordinate) in visited or not (
            0 <= first_coordinate < LENGTH and 0 <= second_coordinate < LENGTH
        ):
            continue
        visited.add((first_coordinate, second_coordinate))
        if board.get_state(second_coordinate, first_coordinate) not in (
            STATE.SHIP,
            STATE.HIT,
        ):
            continue
        ship.append((first_coordinate, second_coordinate))
        for first_delta, second_delta in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            pos_to_check.append(
                (
                    first_coordinate + first_delta,
                    second_coordinate + second_delta,
                )
            )
    return ship


def shot(board: Board, x: int, y: int) -> str:
    """Zmienia stan pola na planszy i zwraca komunikat z globalconfig."""
    state = board.get_state(x, y)
    if state in (STATE.HIT, STATE.MISS):
        return SHOT_WRONG
    if state == STATE.EMPTY:
        board.set_state(x, y, STATE.MISS)
        return SHOT_MISS

    board.set_state(x, y, STATE.HIT)
    ship_cells = get_ship_cells(board, x, y)
    if all(
        board.get_state(column, row) == STATE.HIT
        for column, row in ship_cells
    ):
        return SHOT_KILL
    return SHOT_HIT


def is_still_shooting(message: str) -> bool:
    """Po trafieniu gracz strzela dalej, po pudle zmiana tury."""
    return message != SHOT_MISS


def are_all_sunk(board: Board) -> bool:
    """True, jeśli na planszy nie został żaden nietrafiony kawałek statku."""
    return not any(
        cell.cell_state == STATE.SHIP for row in board.cells for cell in row
    )
