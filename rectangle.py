import unittest

def area(a, b):
    '''Принимает числа а и b, возвращает площадь прямоугольника со сторонами a и b'''
    return a * b


def perimeter(a, b):
    '''Принимает числа а и b, возвращает периметр прямоугольника со сторонами a и b'''
    return 2 * (a + b)

class RectangleTestCase(unittest.TestCase):
    def test_area_zero(self):
        res = area(10, 0)
        self.assertEqual(res, 0)

    def test_area_normal(self):
        res = area(3, 4)
        self.assertEqual(res, 12)

    def test_area_large(self):
        res = area(100, 200)
        self.assertEqual(res, 20000)

    def test_perimeter_zero(self):
        res = perimeter(10, 0)
        self.assertEqual(res, 20)

    def test_perimeter_normal(self):
        res = perimeter(3, 4)
        self.assertEqual(res, 14)

    def test_perimeter_large(self):
        res = perimeter(100, 200)
        self.assertEqual(res, 600)
