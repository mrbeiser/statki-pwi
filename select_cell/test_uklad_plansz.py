"""Tests for board layout."""

import unittest

import globalconfig
from select_cell.uklad_plansz import boards_positions, which_board
from select_cell.wybieranie_pol import select_cell


class TestBoardLayout(unittest.TestCase):
    def test_both_boards_fit(self) -> None:
        left_x, right_x, y = boards_positions()
        side = globalconfig.LENGTH * globalconfig.CELL_SIZE
        self.assertGreaterEqual(left_x, 30)
        self.assertGreaterEqual(right_x - (left_x + side), 40)
        self.assertLessEqual(right_x + side, globalconfig.WIDTH)
        self.assertLessEqual(y + side, globalconfig.HEIGHT - 80)

    def test_left_is_player_board(self) -> None:
        left_x, right_x, y = boards_positions()
        self.assertEqual(which_board((left_x, y)), "player")
        self.assertEqual(which_board((right_x, y)), "opponent")

    def test_click_between_boards(self) -> None:
        left_x, right_x, y = boards_positions()
        side = globalconfig.LENGTH * globalconfig.CELL_SIZE
        self.assertIsNone(which_board((left_x + side + 2, y + 100)))

    def test_click_d5_on_enemy_board(self) -> None:
        _, right_x, y = boards_positions()
        cell_size = globalconfig.CELL_SIZE
        position = (right_x + 3 * cell_size + 5, y + 4 * cell_size + 5)
        self.assertEqual(select_cell(position, right_x, y), (3, 4))
        self.assertEqual(which_board(position), "opponent")

    def test_click_outside_window(self) -> None:
        self.assertIsNone(which_board((-10, -10)))


if __name__ == "__main__":
    unittest.main()
