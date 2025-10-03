import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = Calculator()

    def test_add(self):
        self.assertEqual(self.calc.add(2, 7), 9)
        self.assertEqual(self.calc.add(-1, 8), 7)
        self.assertEqual(self.calc.add(-10, -1), -11)

    def test_subtract(self):
        self.assertEqual(self.calc.subtract(5, 5), 0)
        self.assertEqual(self.calc.subtract(13, 5), 8)
        self.assertEqual(self.calc.subtract(-15, -13), -2)

    def test_multiply(self):
        self.assertEqual(self.calc.multiply(5, 4), 20)
        self.assertEqual(self.calc.multiply(-7, 1), -7)
        self.assertEqual(self.calc.multiply(-21, -14), 294)

    def test_divide(self):
        self.assertEqual(self.calc.divide(10, 2), 5)
        self.assertEqual(self.calc.divide(-20, 2), -10)
        self.assertEqual(self.calc.divide(-100, -2), 50)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calc.divide(10, 0)

if __name__ == '__main__':
    unittest.main()