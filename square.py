import unittest


def area(a):
    '''Принимает число а, возвращает площадь квадрата со стороной a'''
    return a * a


def perimeter(a):
    '''Принимает число a, возвращает периметр квадрата со стороной a'''
    return 4 * a

class SquareTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(0)
        self.assertEqual(res, 0)

    def test_area_normal(self):
        res = area(4)
        self.assertEqual(res, 16)

    def test_area_large(self):
        res = area(100)
        self.assertEqual(res, 10000)

    def test_perimeter_zero(self):
        res = perimeter(0)
        self.assertEqual(res, 0)

    def test_perimeter_normal(self):
        res = perimeter(4)
        self.assertEqual(res, 16)

    def test_perimeter_large(self):
        res = perimeter(100)
        self.assertEqual(res, 400)