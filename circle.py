import math
import unittest


def area(r):
    '''Принимает число r, возвращает площадь круга радиуса r'''
    return math.pi * r * r


def perimeter(r):
    '''Принимает число r, возвращает периметр круга радиуса r'''
    return 2 * math.pi * r


class CircleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_area_normal(self):
        res = area(5)
        self.assertEqual(res, math.pi * 5 * 5)

    def test_area_large(self):
        res = area(100)
        self.assertEqual(res, math.pi * 100 * 100)

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_normal(self):
        res = perimeter(5)
        self.assertEqual(res, 2 * math.pi * 5)

    def test_perimeter_large(self):
        res = perimeter(100)
        self.assertEqual(res, 2 * math.pi * 100)