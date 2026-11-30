# Name: Taufiq Laskar
# GitHub: tlaskar2026
# QCC ID: 24684424
# Course: ET574 - Project II - Group 2
import unittest
from my_math import sqrt, area_of_circle


class TestMyMath(unittest.TestCase):

    def test_sqrt(self):
        self.assertEqual(sqrt(25), 5.0)
        self.assertEqual(sqrt(16), 4.0)
        self.assertEqual(sqrt(0), 0)

    def test_sqrt_negative(self):
        with self.assertRaises(ValueError):
            sqrt(-9)

    def test_area_of_circle(self):
        self.assertAlmostEqual(area_of_circle(5), 78.53975)
        self.assertAlmostEqual(area_of_circle(2), 12.56636)
        self.assertEqual(area_of_circle(0), 0.0)

    def test_area_of_circle_negative(self):
        with self.assertRaises(ValueError):
            area_of_circle(-5)



# Name: Sean Plisner
# GitHub: SeanPlisner
# QCC ID: 24363905
# Course: ET574 - Project II - Group 2

import unittest
from my_math import factorial, area_of_rectangle


class TestFactorial(unittest.TestCase):

    def test_factorial_normal(self):
        self.assertEqual(factorial(5), 120)

    def test_factorial_zero(self):
        self.assertEqual(factorial(0), 1)

    def test_factorial_one(self):
        self.assertEqual(factorial(1), 1)

    def test_factorial_negative(self):
        with self.assertRaises(ValueError):
            factorial(-5)

    def test_factorial_invalid(self):
        with self.assertRaises(TypeError):
            factorial(2.5)


class TestAreaOfRectangle(unittest.TestCase):

    def test_rectangle_normal(self):
        self.assertEqual(area_of_rectangle(10, 5), 50)

    def test_rectangle_zero(self):
        self.assertEqual(area_of_rectangle(0, 5), 0)

    def test_rectangle_decimal(self):
        self.assertEqual(area_of_rectangle(2.5, 4), 10.0)

    def test_rectangle_negative(self):
        with self.assertRaises(ValueError):
            area_of_rectangle(-5, 4)

    def test_rectangle_invalid(self):
        with self.assertRaises(TypeError):
            area_of_rectangle("five", 4)


# Cross-testing by Taufiq Laskar
# Testing Sean Plisner's functions

class TestSeansFunctionsByTaufiq(unittest.TestCase):

    def test_factorial_cross_testing(self):
        # Typical input
        self.assertEqual(factorial(4), 24)

        # Edge case
        self.assertEqual(factorial(0), 1)

        # Invalid input
        with self.assertRaises(ValueError):
            factorial(-3)

    def test_rectangle_cross_testing(self):
        # Typical input
        self.assertEqual(area_of_rectangle(6, 4), 24)

        # Edge case
        self.assertEqual(area_of_rectangle(0, 5), 0)

        # Invalid input
        with self.assertRaises(ValueError):
            area_of_rectangle(-2, 4)


# Cross-testing by Sean Plisner
# Testing Taufiq Laskar's functions

class TestTaufiqFunctionsBySean(unittest.TestCase):

    def test_sqrt_cross_testing(self):
        # Typical input
        self.assertEqual(sqrt(36), 6.0)

        # Edge case
        self.assertEqual(sqrt(0), 0)

        # Invalid input
        with self.assertRaises(ValueError):
            sqrt(-4)

    def test_circle_cross_testing(self):
        # Typical input
        self.assertAlmostEqual(area_of_circle(3), 28.27431)

        # Edge case
        self.assertEqual(area_of_circle(0), 0.0)

        # Invalid input
        with self.assertRaises(ValueError):
            area_of_circle(-3)



if __name__ == "__main__":
    unittest.main()
