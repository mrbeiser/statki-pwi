"""Tests for game time helpers."""

import unittest

from select_cell.czas_gry import (
    can_select,
    format_time,
    game_time,
    seconds_left,
)


class TestGameTime(unittest.TestCase):
    def test_start(self) -> None:
        self.assertEqual(seconds_left(1000, 1000), 60)
        self.assertTrue(can_select(1000, 1000))

    def test_almost_one_minute(self) -> None:
        self.assertEqual(seconds_left(1000, 60999), 1)
        self.assertTrue(can_select(1000, 60999))

    def test_exactly_one_minute(self) -> None:
        self.assertEqual(seconds_left(1000, 61000), 0)
        self.assertFalse(can_select(1000, 61000))

    def test_after_time_limit(self) -> None:
        self.assertEqual(seconds_left(1000, 81000), 0)
        self.assertFalse(can_select(1000, 81000))

    def test_reset(self) -> None:
        self.assertFalse(can_select(1000, 61000))
        self.assertTrue(can_select(61000, 61000))
        self.assertEqual(seconds_left(61000, 61000), 60)

    def test_game_time(self) -> None:
        self.assertEqual(game_time(1000, 1000), 0)
        self.assertEqual(game_time(1000, 61999), 60)
        self.assertEqual(game_time(1000, 126000), 125)

    def test_format_clock(self) -> None:
        self.assertEqual(format_time(0), "00:00")
        self.assertEqual(format_time(65), "01:05")
        self.assertEqual(format_time(3600), "01:00:00")
        self.assertEqual(format_time(3661), "01:01:01")

    def test_negative_time(self) -> None:
        with self.assertRaises(ValueError):
            format_time(-1)


if __name__ == "__main__":
    unittest.main()
