"""
Тесты для итератора
"""

import unittest
from fib_iterator import FibonacchiLst


class TestFibIterator(unittest.TestCase):

    def test_normal(self):
        result = list(FibonacchiLst(list(range(10))))
        self.assertEqual(result, [0, 1, 2, 3, 5, 8])

    def test_empty(self):
        result = list(FibonacchiLst([]))
        self.assertEqual(result, [])

    def test_small(self):
        result = list(FibonacchiLst([1, 1]))
        self.assertEqual(result, [1, 1])