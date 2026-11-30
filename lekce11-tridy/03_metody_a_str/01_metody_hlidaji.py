# ---------------------------------------------
#  Metody hlídají pravidla
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Účet má pravidlo: do mínusu jít nejde. Ve slovníkové verzi
# z první složky ho hlídala funkce vyber. Teď ho hlídá metoda:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")

    def muze_vybrat(self, castka):
        return self.zustatek >= castka

    def vloz(self, castka):
        if castka <= 0:
            print("Vložit jde jen kladnou částku.")
        else:
            self.zustatek += castka

    def vyber(self, castka):
        if self.muze_vybrat(castka):
            self.zustatek -= castka
        else:
            print("Na účtu není dost peněz.")

    def preved(self, komu, castka):
        if self.muze_vybrat(castka):
            self.zustatek -= castka
            komu.vloz(castka)
        else:
            print("Na účtu není dost peněz.")


anna = Ucet("Anna", 1000)

anna.vyber(5000)    # Na účtu není dost peněz.
anna.vloz(-200)     # Vložit jde jen kladnou částku.
anna.vyber(300)
anna.vypis()        # Anna: 700 Kč


# Metoda muze_vybrat nic nevypisuje ani nemění. Vrací True nebo
# False, jako funkce v lekci 5, a výsledek můžeš použít v podmínce:
if anna.muze_vybrat(500):
    print("Na nové boty to stačí.")     # Na nové boty to stačí.


# Metoda vyber volá jinou metodu téhož účtu:
# self.muze_vybrat(castka). Přes self, protože jde o tentýž objekt.
# Samotné muze_vybrat(castka) by skončilo hláškou NameError, jako
# atribut bez self.
#
# Pravidlo, kolik je dost, je tak napsané jen jednou. Kdyby banka
# povolila jít o 500 Kč do mínusu, změníš jen muze_vybrat.


# Python ti ale nezakáže změnit atribut napřímo:
#
#     anna.zustatek = -5000
#
# Projde to a pravidlo nikdo nezkontroluje. Platí dohoda: data objektu
# měníš jeho metodami. Kdo píše anna.zustatek = ..., obchází pravidla,
# která jsi do třídy dala.


# Metoda může dostat i jiný objekt. Převod mezi účty v metodě preved
# odečte peníze z jednoho účtu (self) a vloží je na druhý (komu):
petra = Ucet("Petra")

anna.preved(petra, 400)
anna.vypis()        # Anna: 300 Kč
petra.vypis()       # Petra: 400 Kč

# Uvnitř preved je self anna a komu petra. Na druhý účet se peníze
# dostanou jeho metodou vloz, podle dohody výš.
