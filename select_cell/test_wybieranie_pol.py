"""Tests for selecting board cells."""

import unittest

import globalconfig
from select_cell.wybieranie_pol import cell_name, select_cell


class TestSelectingCells(unittest.TestCase):
    X: int = (globalconfig.WIDTH - globalconfig.LENGTH * globalconfig.CELL_SIZE) // 2
    Y: int = (globalconfig.HEIGHT - globalconfig.LENGTH * globalconfig.CELL_SIZE) // 2

    def test_top_left_corner(self) -> None:
        self.assertEqual(select_cell((self.X, self.Y), self.X, self.Y), (0, 0))

    def test_bottom_right_corner(self) -> None:
        side = globalconfig.LENGTH * globalconfig.CELL_SIZE
        self.assertEqual(
            select_cell((self.X + side - 1, self.Y + side - 1), self.X, self.Y), (9, 9)
        )

    def test_d5(self) -> None:
        x = self.X + 3 * globalconfig.CELL_SIZE + 4
        y = self.Y + 4 * globalconfig.CELL_SIZE + 6
        self.assertEqual(select_cell((x, y), self.X, self.Y), (3, 4))
        self.assertEqual(cell_name((3, 4)), "D5")

    def test_cell_boundary(self) -> None:
        x = self.X + globalconfig.CELL_SIZE
        y = self.Y + globalconfig.CELL_SIZE
        self.assertEqual(select_cell((x, y), self.X, self.Y), (1, 1))

    def test_click_outside_left_side(self) -> None:
        self.assertIsNone(select_cell((self.X - 1, self.Y + 100), self.X, self.Y))

    def test_click_outside_top(self) -> None:
        self.assertIsNone(select_cell((self.X + 100, self.Y - 1), self.X, self.Y))

    def test_click_outside_right_side(self) -> None:
        right_edge = self.X + globalconfig.LENGTH * globalconfig.CELL_SIZE
        self.assertIsNone(select_cell((right_edge, self.Y + 100), self.X, self.Y))

    def test_click_outside_bottom(self) -> None:
        bottom_edge = self.Y + globalconfig.LENGTH * globalconfig.CELL_SIZE
        self.assertIsNone(select_cell((self.X + 100, bottom_edge), self.X, self.Y))

    def test_cell_name_format(self) -> None:
        self.assertEqual(cell_name((0, 0)), "A1")
        self.assertEqual(cell_name((9, 9)), "J10")

    def test_name_outside_board(self) -> None:
        with self.assertRaises(ValueError):
            cell_name((10, 0))


if __name__ == "__main__":
    unittest.main()
