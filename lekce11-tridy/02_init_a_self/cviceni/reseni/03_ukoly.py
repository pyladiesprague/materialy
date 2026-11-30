# Řešení cvičení 3 – __init__ a self
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Ukol pro seznam úkolů:
#    - __init__ dostane název úkolu. Nový úkol není hotový, takže
#      atribut hotovo je na začátku False,
#    - metoda splnit označí úkol jako hotový,
#    - metoda vypis vypíše úkol s [x], když je hotový, jinak s [ ].
#
#    Vytvoř tři úkoly, jeden splň a všechny vypiš:
#
#      [ ] nakoupit
#      [x] zavolat babičce
#      [ ] uklidit kuchyň


class Ukol:
    def __init__(self, nazev):
        self.nazev = nazev
        # Atribut nemusí přijít z parametru. Tady je pro každý nový
        # úkol stejný.
        self.hotovo = False

    def splnit(self):
        self.hotovo = True

    def vypis(self):
        if self.hotovo:
            print(f"[x] {self.nazev}")
        else:
            print(f"[ ] {self.nazev}")


nakup = Ukol("nakoupit")
babicka = Ukol("zavolat babičce")
kuchyn = Ukol("uklidit kuchyň")

babicka.splnit()

nakup.vypis()
babicka.vypis()
kuchyn.vypis()
