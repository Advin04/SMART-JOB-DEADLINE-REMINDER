import unittest

from calculator import calculate


class CalculatorTests(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calculate(2, "+", 3), 5)

    def test_subtract(self):
        self.assertEqual(calculate(9, "-", 4), 5)

    def test_multiply(self):
        self.assertEqual(calculate(6, "*", 7), 42)

    def test_divide(self):
        self.assertEqual(calculate(10, "/", 4), 2.5)

    def test_divide_rounds_to_four_places(self):
        self.assertEqual(calculate(1, "/", 3), 0.3333)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            calculate(1, "/", 0)

    def test_unknown_operator(self):
        with self.assertRaises(ValueError):
            calculate(1, "%", 2)


if __name__ == "__main__":
    unittest.main()
