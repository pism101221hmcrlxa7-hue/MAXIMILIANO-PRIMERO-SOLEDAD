"""Calcular el area de un rectangulo"""
import unittest

def area_rectangulo(base,altura):
    """Devuelbe el area de un rectangulo"""
    return base*altura
class PruebaArea(unittest.TestCase):
    def test_area_rectangulo(self):
        self.assertEqual(area_rectangulo(5,3),15)
    def test_area_cero(self):
        self.assertEqual(area_rectangulo(5,0),0)