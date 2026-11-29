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