# Cvičení 2 – Metody a __str__
# Spusť soubor (Run). Výsledek je špatně. Najdi chybu debuggerem a oprav.

# Anna posílá Petře 200 Kč. Program má vypsat:
#
#      Účet Anna: 800 Kč
#      Účet Petra: 700 Kč
#
#    Nic nespadne, jen čísla nesedí. Dej breakpoint na řádek
#    anna.preved(petra, 200) a spusť debugger. Na tom řádku klikni na
#    Step Into. V panelu Variables rozbal self a komu a podívej se, který
#    účet je který. Pak krokuj dál a sleduj, z kterého účtu peníze ubydou.
#    Když budeš krokovat do vyber a vloz, podívej se, kdo je self tam.

class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def muze_vybrat(self, castka):
        return self.zustatek >= castka

    def vloz(self, castka):
        self.zustatek += castka

    def vyber(self, castka):
        if self.muze_vybrat(castka):
            self.zustatek -= castka
        else:
            print("Na účtu není dost peněz.")

    def preved(self, komu, castka):
        if self.muze_vybrat(castka):
            komu.vyber(castka)
            self.vloz(castka)
        else:
            print("Na účtu není dost peněz.")


anna = Ucet("Anna", 1000)
petra = Ucet("Petra", 500)

anna.preved(petra, 200)

print(anna)
print(petra)
