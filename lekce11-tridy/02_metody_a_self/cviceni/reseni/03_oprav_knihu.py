# Řešení cvičení 3 – Metody a self
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Program s třídou Kniha má tři chyby. Spusť ho, přečti hlášku,
#    oprav první chybu a spusť znovu. Tak dál, dokud nevypíše:
#
#      Saturnin (Zdeněk Jirotka), 200 stran
#      Saturnin je krátká kniha.
#      Babička (Božena Němcová), 300 stran
#      Babička je dlouhá kniha.


class Kniha:
    def __init__(self, nazev, autor, stran):
        self.nazev = nazev
        self.autor = autor
        self.stran = stran

    # Chyba 1: chybělo self.
    # TypeError: Kniha.vypis() takes 0 positional arguments but 1 was given
    def vypis(self):
        print(f"{self.nazev} ({self.autor}), {self.stran} stran")

    def vypis_delku(self):
        # Chyba 3: stran bez self. je obyčejná proměnná a ta tu není.
        # NameError: name 'stran' is not defined
        if self.stran < 250:
            print(f"{self.nazev} je krátká kniha.")
        else:
            print(f"{self.nazev} je dlouhá kniha.")


saturnin = Kniha("Saturnin", "Zdeněk Jirotka", 200)
saturnin.vypis()
# Chyba 2: překlep v názvu metody. Hláška je stejná jako u překlepu
# v atributu: objekt nic takového nemá.
# AttributeError: 'Kniha' object has no attribute 'vypis_delka'. Did you mean: 'vypis_delku'?
saturnin.vypis_delku()

babicka = Kniha("Babička", "Božena Němcová", 300)
babicka.vypis()
babicka.vypis_delku()
