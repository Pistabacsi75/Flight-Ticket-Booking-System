# test_service.py
# Egységtesztek a foglalási szolgáltatáshoz

import unittest
from datetime import datetime, timedelta
from models import BelfoldiJarat, NemzetkoziJarat, LegiTarsasag
from service import FoglalasiSzolgaltatas

class TestFoglalasiSzolgaltatas(unittest.TestCase):
    def setUp(self):
        self.legitarsasag = LegiTarsasag("TesztAir")
        self.j1 = BelfoldiJarat("B101", "Budapest", 15000, datetime.now() + timedelta(days=2))
        self.j2 = NemzetkoziJarat("N202", "London", 55000, datetime.now() + timedelta(days=3))
        self.legitarsasag.jarat_hozzaadas(self.j1)
        self.legitarsasag.jarat_hozzaadas(self.j2)
        self.szolg = FoglalasiSzolgaltatas(self.legitarsasag)

    def test_jegy_foglalasa_sikeres(self):
        ar = self.szolg.jegy_foglalasa("Teszt Elek", "B101")
        self.assertEqual(ar, 15000)
        self.assertEqual(len(self.szolg.foglalasok), 1)

    def test_jegy_foglalasa_nem_letezo_jarat(self):
        with self.assertRaises(ValueError):
            self.szolg.jegy_foglalasa("Teszt Elek", "X999")

    def test_jegy_foglalasa_multbeli_datum(self):
        """A múltbéli járatot nem lehet foglalni."""
        repult = BelfoldiJarat("B303", "Debrecen", 12000, datetime.now() - timedelta(days=1))
        self.legitarsasag.jarat_hozzaadas(repult)
        with self.assertRaises(ValueError):
            self.szolg.jegy_foglalasa("Teszt Elek", "B303")

    def test_foglalas_lemondasa_sikeres(self):
        self.szolg.jegy_foglalasa("Teszt Elek", "B101")
        self.szolg.foglalas_lemondasa("Teszt Elek", "B101")
        self.assertEqual(len(self.szolg.foglalasok), 0)

    def test_foglalas_lemondasa_nem_letezo(self):
        with self.assertRaises(ValueError):
            self.szolg.foglalas_lemondasa("Teszt Elek", "B101")

    def test_foglalasok_listazasa(self):
        self.szolg.jegy_foglalasa("Teszt Elek", "B101")
        lista = self.szolg.foglalasok_listazasa()
        self.assertEqual(len(lista), 1)

if __name__ == "__main__":
    unittest.main()
