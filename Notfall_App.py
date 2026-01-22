class telefonnummer:
    def telefonnummer_ändern(self, nummer: str) -> str:
        nummer = nummer.replace(" ", "")

        if nummer.startswith("49"):
            return "0" + nummer[2:]
        elif nummer.startswith("33"):
            return "0" + nummer[2:]
        else:
            return nummer






nummer = telefonnummer()

print(nummer.telefonnummer_ändern("49 32  33232 3232"))