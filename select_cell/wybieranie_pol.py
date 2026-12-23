"""wybieranie pól na planszy"""

from globalconfig import (
    CELL_SIZE,
    LENGTH
)

def select_cell(
    mouse_pos: tuple[int, int],
    x_board: int,
    y_board: int,
) -> tuple[int, int] | None:
    """zwróć wiersz kolumna od 0 lub none gdy kliknięto poza planszą"""
    x, y = mouse_pos
    if CELL_SIZE <= 0 or LENGTH <= 0:
        raise ValueError("Niepoprawny rozmiar pola lub planszy")

    relative_x = x - x_board
    relative_y = y - y_board
    side = CELL_SIZE * LENGTH
    if not (0 <= relative_x < side and 0 <= relative_y < side):
        return None

    column = int(relative_x // CELL_SIZE)
    row = int(relative_y // CELL_SIZE)
    return column, row


def cell_name(cell: tuple[int, int] | None) -> str:
    """przykład 4 3 d5"""
    if cell is None:
        return "poza planszą"
    column, row = cell
    if not (0 <= column < LENGTH and
            0 <= row < LENGTH):
        raise ValueError("Pole poza planszą")
    return f"{chr(ord('A') + column)}{row + 1}"
