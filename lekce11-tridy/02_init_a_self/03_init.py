# ---------------------------------------------
#  __init__: objekt má data hned od začátku
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Zatím jsi atributy nastavovala až po vytvoření účtu, a když jsi na
# nějaký zapomněla, spadlo to později. Metoda __init__ to vyřeší.
# Python ji zavolá sám, hned jak objekt vznikne:
class Ucet:
    def __init__(self, majitel, zustatek):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")

    def vloz(self, castka):
        self.zustatek += castka


# Co napíšeš do závorek při vytvoření účtu, dostane __init__
# do parametrů, které následují po self:
anna = Ucet("Anna", 1000)
petra = Ucet("Petra", 250)

anna.vypis()        # Anna: 1000 Kč
petra.vypis()       # Petra: 250 Kč

# Řádek self.majitel = majitel vypadá zvláštně. Vlevo je atribut
# objektu (self.majitel), vpravo parametr metody (majitel). Jmenují se
# stejně, protože obsahují totéž. Parametr po skončení __init__ zmizí,
# atribut zůstane v objektu.


# Teď už účet bez majitele nevytvoříš. Python to nedovolí hned na
# řádku, kde objekt vzniká:
#
#     jana = Ucet()
#     TypeError: Ucet.__init__() missing 2 required positional
#     arguments: 'majitel' and 'zustatek'


# Parametry __init__ můžou mít výchozí hodnotu, jako parametry funkcí
# v lekci 5. Nový účet bývá prázdný. Třída napsaná znovu nahradí tu
# předchozí, jako když do proměnné přiřadíš novou hodnotu:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")


jana = Ucet("Jana")
jana.vypis()        # Jana: 0 Kč

eva = Ucet("Eva", 3000)
eva.vypis()         # Eva: 3000 Kč


# Dvě podtržítka na začátku a na konci jména znamenají, že metodu volá
# Python sám ve chvíli, kdy ji potřebuje. Takových metod je víc, další
# uvidíš ve třetí složce. init je zkratka anglického initialize,
# připravit.
