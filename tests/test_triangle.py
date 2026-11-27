import unittest
from figures.triangle import area, perimeter


class TestTriangle(unittest.TestCase):

        def test_area(self):
                self.assertEqual(area(4, 5), 10)

        def test_area_zero_five(self):
                self.assertEqual(area(0, 5), 0)

        def test_area_zero_height(self):
                self.assertEqual(area(4, 0), 0)

        def test_area_float_int(self):
                self.assertEqual(area(2.5, 4), 5)

        def test_area_negative_side(self):
                with self.assertRaises(ValueError):
                        area(-5, 10)

        def test_area_negative_height(self):
                with self.assertRaises(ValueError):
                        area(5, -10)


        def test_perimeter(self):
                self.assertEqual(perimeter(3, 4, 5), 12)

        def test_perimeter_equal_sides(self):
                self.assertEqual(perimeter(5, 5, 5), 15)

        def test_perimeter_zero(self):
                self.assertEqual(perimeter(0, 0, 0), 0)

        def test_perimeter_float(self):
                self.assertEqual(perimeter(1.5, 2.5, 3), 7)

        def test_perimeter_negative_side(self):
                with self.assertRaises(ValueError):
                        perimeter(-3, 4, 5)
