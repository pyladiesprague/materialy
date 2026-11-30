# ---------------------------------------------
#  První třída
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Třída začíná slovem class, za ním je název a dvojtečka. Uvnitř,
# odsazeně, je popsané, co třída obsahuje. Náš účet má majitele
# a zůstatek:
class Ucet:
    def __init__(self, majitel, zustatek):
        self.majitel = majitel
        self.zustatek = zustatek


# Objekt podle třídy vytvoříš tak, že třídu zavoláš, jako int("42").
# Do závorek napíšeš údaje nového účtu:
anna = Ucet("Anna", 1000)

# Údajům uloženým v objektu se říká atributy. Čteš je přes tečku:
print(anna.majitel)         # Anna
print(anna.zustatek)        # 1000

# Atribut je trochu jako klíč ve slovníku: anna.zustatek místo
# anna["zustatek"].
#
# Objektu vytvořenému podle třídy se říká instance. anna je instance
# třídy Ucet.


# Jak se data do objektu dostala? Když objekt vzniká, Python zavolá
# funkci __init__ ze třídy. Říká se
# jí konstruktor: připraví nový objekt, aby měl všechna data, která
# potřebuje. init je zkratka anglického initialize, připravit.
#
# Údaje ze závorek dostane konstruktor do parametrů majitel a zustatek.
# Navíc dostane jako první parametr self. To je nový objekt, který se
# právě vytváří. Za self Python dosadí objekt sám, ty ho do závorek
# nepíšeš.
#
# Řádek self.majitel = majitel uloží majitele do objektu. Vlevo je
# údaj objektu, vpravo parametr. Jmenují se stejně, protože obsahují
# totéž. Parametr po skončení __init__ zmizí, údaj v objektu zůstane.


# Podle jedné třídy vytvoříš objektů, kolik chceš. Každý má svoje data:
petra = Ucet("Petra", 250)

print(petra.zustatek)       # 250
print(anna.zustatek)        # 1000

print(type(petra))          # <class '__main__.Ucet'>

# __main__ znamená, že třída vznikla v tvém programu, ne v Pythonu.


# Účet bez majitele nevytvoříš. Python to nedovolí hned na řádku, kde
# objekt vzniká:
#
#     jana = Ucet()
#     TypeError: Ucet.__init__() missing 2 required positional
#     arguments: 'majitel' and 'zustatek'
#
# To je rozdíl proti slovníku z minulého souboru: účet má všechna data
# od začátku.


# Parametry konstruktoru můžou mít výchozí hodnotu, jako parametry
# funkcí v lekci 5. Nový účet bývá prázdný.
#
# A atribut nemusí přijít z parametru. Konstruktor může nastavit i údaj,
# který má každý nový účet stejný. Třeba historii vkladů a výběrů: nový
# účet žádné nemá, takže je to prázdný seznam.
#
# Třída napsaná znovu nahradí tu předchozí, jako když do proměnné
# přiřadíš novou hodnotu:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek
        self.historie = []


jana = Ucet("Jana")
print(jana.zustatek)        # 0
print(jana.historie)        # []


# Dvě podtržítka na začátku a na konci jména znamenají, že funkci volá
# Python sám ve chvíli, kdy ji potřebuje. Takových je víc, další uvidíš
# ve třetí složce.
#
# Názvy tříd začínají velkým písmenem. Má-li název víc slov, začíná
# velkým písmenem každé: SporiciUcet. Názvy objektů a atributů se píšou
# malými písmeny s podtržítkem, jako proměnné. str, int a list jsou
# malými písmeny jen z historických důvodů.


# Účet zatím jen drží data. Vložit nebo vybrat peníze ještě neumí. To ho
# naučíš v další složce.
