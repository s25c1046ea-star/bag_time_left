# SPDX-FileCopyrightText: 2026 合志壮良
# SPDX-License-Identifier: MIT
import tempfile
import unittest

from bag_time_left.estimate import GIB, MIB, measure, seconds_left


class TestEstimate(unittest.TestCase):
    def test_reserve(self):
        self.assertEqual(seconds_left(6 * GIB, 10, 1), 512)

    def test_floor(self):
        self.assertEqual(seconds_left(19 * MIB, 10, 0), 1)

    def test_at_reserve(self):
        self.assertEqual(seconds_left(GIB, 5, 1), 0)

    def test_below_reserve(self):
        self.assertEqual(seconds_left(100, 5, 1), 0)

    def test_bad_parameters(self):
        for rate, reserve in [(0, 1), (-1, 1), (1, -1)]:
            with self.assertRaises(ValueError):
                seconds_left(GIB, rate, reserve)

    def test_filesystem(self):
        with tempfile.TemporaryDirectory() as path:
            self.assertGreaterEqual(measure(path, 10, 1), 0)
        with self.assertRaises(FileNotFoundError):
            measure(path, 10, 1)
