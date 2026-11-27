import unittest
import math
from figures.circle import area, perimeter

class TestCircle(unittest.TestCase):

        def test_area(self):
                self.assertEqual(area(5), math.pi*25)

        def test_area_zero(self):
                self.assertEqual(area(0), 0)

        def test_area_one(self):
                self.assertEqual(area(1), math.pi)

        def test_area_radius_100(self):
                self.assertEqual(area(100), math.pi*10000)

        def test_area_negative_radius(self):
                with self.assertRaises(ValueError):
                        area(-5)    


        def test_perimeter(self):
                self.assertEqual(perimeter(10), math.pi*20)

        def test_perimeter_null(self):
                self.assertEqual(perimeter(0), 0)

        def test_perimeter_one(self):
                self.assertEqual(perimeter(1), 2*math.pi)

        def test_perimeter_radius_two(self):
                self.assertEqual(perimeter(2), 4*math.pi)

        def test_perimeter_negative_radius(self):
                with self.assertRaises(ValueError):
                        area(-5) 

