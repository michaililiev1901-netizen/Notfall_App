class Termin:
    """
    Service zur Prüfung, ob ein Beratungstermin buchbar ist.
    """

    def ist_termin_verfuegbar(self, wochentag: str, uhrzeit: int) -> bool:

        if wochentag.lower() in ["samstag", "sonntag"]:
            return False

        if uhrzeit < 8 or uhrzeit > 16:
            return False

        return True





