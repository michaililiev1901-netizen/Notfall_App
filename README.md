Termin-Buchungssystem (Appointment Booking System)
Ein einfaches Python-Projekt zur Prüfung der Verfügbarkeit von Beratungsterminen.
Übersicht
Dieses Projekt besteht aus einem Service, der prüft, ob ein Beratungstermin zu einem bestimmten Wochentag und einer bestimmten Uhrzeit buchbar ist.
Dateien

Notfall_App.py - Enthält die Termin-Klasse mit der Geschäftslogik
test_termin.py - Unit-Tests für den Termin-Service

Tests ausführen
bashpython -m unittest test_termin.py
Oder mit verbose Output:
bashpython -m unittest test_termin.py -v
Testabdeckung
Die Tests überprüfen:

✓ Verfügbarkeit an Werktagen
✓ Nichtverfügbarkeit am Wochenende
✓ Nichtverfügbarkeit außerhalb der Geschäftszeiten (zu früh/zu spät)
