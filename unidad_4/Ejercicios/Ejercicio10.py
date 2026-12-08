"""Comvertir grados celcius a fahrenheit"""
def celcius_a_fahrenheit(celcius):
    return celcius  *  9 / 5 + 32
class PrubaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celcius_a_fahrenheit()):
