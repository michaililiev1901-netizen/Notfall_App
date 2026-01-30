import unittest
from Notfall_App import Termin


class TestTerminService(unittest.TestCase):

    def setUp(self):
        self.service = Termin()

    def test_termin_ist_werktag(self):
        self.assertTrue(self.service.ist_termin_verfuegbar("Montag", 10))

    def test_termin_ist_wochenende(self):
        self.assertFalse(self.service.ist_termin_verfuegbar("Samstag", 11))

    def test_termin_zu_frueh(self):
        self.assertFalse(self.service.ist_termin_verfuegbar("Dienstag", 7))

    def test_termin_zu_spaet(self):
        self.assertFalse(self.service.ist_termin_verfuegbar("Mittwoch", 18))
