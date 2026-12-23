"""pozycje plansz"""

from typing import Literal

from globalconfig import WIDTH, HEIGHT, LENGTH, CELL_SIZE


def boards_positions() -> tuple[int, int, int]:
    """oblicza pozycje obu plansz"""
    side = LENGTH * CELL_SIZE
    x_player = 32
    x_enemy = WIDTH - side - 8
    y = 148

    if LENGTH <= 0 or CELL_SIZE <= 0:
        raise ValueError("Rozmiary planszy i pola muszą być dodatnie")
    if x_enemy - (x_player + side) < 40:
        raise ValueError("Okno za wąskie na dwie plansze 10x10 z numeracją")
    if HEIGHT - (y + side) < 80:
        raise ValueError("Okno za niskie na dwie plansze i komunikaty")
    return x_player, x_enemy, y


def which_board(mouse_pos: tuple[int, int]) -> Literal["gracz", "przeciwnik"] | None:
    """zwraca gracz przeciwnik lub none na podstawie kliknięcia"""
    from select_cell.wybieranie_pol import select_cell

    x_player, x_enemy, y = boards_positions()
    if select_cell(mouse_pos, x_player, y) is not None:
        return "gracz"
    if select_cell(mouse_pos, x_enemy, y) is not None:
        return "przeciwnik"
    return None
