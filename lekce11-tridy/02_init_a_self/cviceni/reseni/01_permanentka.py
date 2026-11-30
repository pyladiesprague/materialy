# Řešení cvičení 1 – __init__ a self
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Tenhle program drží permanentku do bazénu ve slovníku a vedle má
#    funkce, které s ní pracují. Přepiš ho na třídu Permanentka:
#    - údaje majitel a vstupy nastaví __init__, vstupy mají výchozí
#      hodnotu 10,
#    - z funkcí udělej metody vypis, pouzij a dobij.
#    Program pod funkcemi přepiš tak, aby používal objekty. Vypsat má
#    totéž co teď:
#
#      Anna: zbývá 10 vstupů
#      Anna: zbývá 9 vstupů
#      Petra: zbývá 0 vstupů
#      Permanentka je vyčerpaná.
#      Petra: zbývá 5 vstupů


class Permanentka:
    def __init__(self, majitel, vstupy=10):
        self.majitel = majitel
        self.vstupy = vstupy

    def vypis(self):
        print(f"{self.majitel}: zbývá {self.vstupy} vstupů")

    def pouzij(self):
        if self.vstupy == 0:
            print("Permanentka je vyčerpaná.")
        else:
            self.vstupy -= 1

    def dobij(self, pocet):
        self.vstupy += pocet


# Postup byl u každé funkce stejný: první parametr se přejmenoval
# na self a permanentka["vstupy"] na self.vstupy.

anna = Permanentka("Anna")
petra = Permanentka("Petra", 0)

anna.vypis()
anna.pouzij()
anna.vypis()

petra.vypis()
petra.pouzij()
petra.dobij(5)
petra.vypis()
