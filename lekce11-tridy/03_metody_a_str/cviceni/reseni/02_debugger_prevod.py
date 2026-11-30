# Řešení cvičení 2 – Metody a __str__
# Opravený program. Pod ním je, co ukázal debugger.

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
            self.vyber(castka)
            komu.vloz(castka)
        else:
            print("Na účtu není dost peněz.")


anna = Ucet("Anna", 1000)
petra = Ucet("Petra", 500)

anna.preved(petra, 200)

print(anna)
print(petra)

# Původně program vypsal Anna 1200 Kč a Petra 300 Kč. Peníze tekly
# opačným směrem.
#
# Po Step Into do preved je v panelu Variables self s majitelem Anna
# a komu s majitelkou Petra. Na řádku komu.vyber(castka) se po dalším
# Step Into ocitneš ve vyber a self je tam Petra: vybíralo se z jejího
# účtu. Ve vloz je pak self Anna.
#
# Ve vyber a vloz je self vždycky ten objekt, na kterém se metoda
# zavolala, tady komu nebo self z preved. Vybrat se má z účtu, který
# posílá (self), vložit na ten, který dostává (komu).
