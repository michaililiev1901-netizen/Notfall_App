import unittest
from Notfall_App import telefonnummer

class Test_telefonnummer(unittest.TestCase):
    def setUp(self):
        self.telefonnummer = telefonnummer()

    def test_ohne_leerzeichen(self):
        self.assertEqual(self.telefonnummer.telefonnummer_ändern(" 0170 1234567 "), "01701234567")


    def test_49_entfernen(self):
        self.assertEqual(self.telefonnummer.telefonnummer_ändern("49 170 1234567"), "01701234567")

    def test_33_entfernen(self):
        self.assertEqual(self.telefonnummer.telefonnummer_ändern("33 170 1234567"), "01701234567")

    def test_nummer_gleich(self):
        self.assertEqual(self.telefonnummer.telefonnummer_ändern("01701234567"),"01701234567")

if __name__ == '__main__':
    unittest.main()
