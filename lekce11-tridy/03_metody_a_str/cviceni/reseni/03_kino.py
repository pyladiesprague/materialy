# Řešení cvičení 3 – Metody a __str__
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Tohle je sál v kině z lekce 10, napsaný funkcemi. Každá funkce
#    dostává sál jako první vstup. Přepiš ho na třídu Sal:
#    - __init__ dostane počet řad a míst a sál postaví (atribut mista),
#    - funkce rezervuj, zrus a pocet_volnych budou metody,
#    - z funkce zobraz bude __str__. Pozor, zobraz vypisuje, __str__
#      musí text vrátit. Řádky spoj pomocí \n, jako v košíku.
#    Program pod funkcemi přepiš tak, aby používal objekt. Vypsat má
#    totéž co teď:
#
#              1 2 3 4 5
#      řada 1  . . . . .
#      řada 2  . . X . .
#      řada 3  . . . . .
#      Místo je obsazené.
#      Volných míst: 13
#
#    Pak vytvoř druhý sál se 2 řadami po 3 místech a vypiš ho. Na tom
#    je vidět, k čemu je třída: dva sály, každý se svými daty, a metody
#    napsané jen jednou.

RAD = 3
MIST = 5


class Sal:
    def __init__(self, rady, mist):
        # Stejné stavění jako ve vytvor_sal, jen se sál neuloží do
        # proměnné, ale do atributu.
        self.mista = []
        for i in range(rady):
            rada = []
            for j in range(mist):
                rada.append(None)
            self.mista.append(rada)

    def __str__(self):
        text = "        "
        for misto in range(1, len(self.mista[0]) + 1):
            text += f"{misto} "

        # Kde zobraz volal print, __str__ přidá do textu nový řádek.
        for cislo_rady, rada in enumerate(self.mista, start=1):
            znaky = ""
            for jmeno in rada:
                if jmeno is None:
                    znaky += ". "
                else:
                    znaky += "X "
            text += f"\nřada {cislo_rady}  {znaky}"
        return text

    def rezervuj(self, rada, misto, jmeno):
        if self.mista[rada - 1][misto - 1] is not None:
            return False
        self.mista[rada - 1][misto - 1] = jmeno
        return True

    def zrus(self, rada, misto):
        if self.mista[rada - 1][misto - 1] is None:
            return False
        self.mista[rada - 1][misto - 1] = None
        return True

    def pocet_volnych(self):
        pocet = 0
        for rada in self.mista:
            for jmeno in rada:
                if jmeno is None:
                    pocet += 1
        return pocet


sal = Sal(RAD, MIST)
sal.rezervuj(2, 3, "Anna")
sal.rezervuj(1, 1, "Petra")
sal.zrus(1, 1)

print(sal)
if not sal.rezervuj(2, 3, "Jana"):
    print("Místo je obsazené.")
sal.rezervuj(3, 5, "Eva")
print(f"Volných míst: {sal.pocet_volnych()}")

maly = Sal(2, 3)
print(maly)
