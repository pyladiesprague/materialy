# ---------------------------------------------
#  Chyby, na které narazíš
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# U tříd se opakuje pár chyb. Hlášky vypadají složitě, ale každá
# ukazuje na jedno místo. Tady je správný účet:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")


anna = Ucet("Anna", 1000)
anna.vypis()        # Anna: 1000 Kč

# A teď, co se stane, když se něco pokazí. Rozbité verze jsou
# v komentářích, ať soubor doběhne. Klidně si je vyzkoušej.


# 1. Metoda bez self:
#
#     def vypis():
#         print("...")
#
#     anna.vypis()
#     TypeError: Ucet.vypis() takes 0 positional arguments but 1 was given
#
# Ty jsi žádný argument nepředala, ale Python ano: objekt anna za self.
# Metoda žádné místo pro něj nemá. Když hláška počítá jeden argument
# navíc, chybí self.


# 2. Atribut bez self. uvnitř metody:
#
#     def vypis(self):
#         print(f"{majitel}: {zustatek} Kč")
#
#     NameError: name 'majitel' is not defined. Did you mean: 'self.majitel'?
#
# Samotné majitel je obyčejná proměnná a ta v metodě není. Atribut
# objektu je vždycky self.majitel. Část od Did you mean přidává jen
# novější Python, starší napíše jen první větu.


# 3. Při vytvoření chybí argument:
#
#     jana = Ucet()
#     TypeError: Ucet.__init__() missing 1 required positional argument: 'majitel'
#
# Hláška říká, který parametr __init__ chybí.


# 4. Překlep v názvu atributu:
#
#     print(anna.zustatk)
#     AttributeError: 'Ucet' object has no attribute 'zustatk'. Did you mean: 'zustatek'?
#
# I tady novější Python poradí, co jsi nejspíš myslela. Stejnou hlášku
# dostaneš, když v konstruktoru napíšeš zustatek = zustatek bez self.
# Údaj se pak do objektu neuloží.


# 5. Jedno podtržítko místo dvou:
#
#     def _init_(self, majitel, zustatek=0):
#
#     jana = Ucet("Jana")
#     TypeError: Ucet() takes no arguments
#
# _init_ je pro Python obyčejná metoda, sám ji nezavolá. Třída tak
# žádné __init__ nemá a nečeká žádné argumenty. Když hláška tvrdí, že
# třída nebere argumenty, a ty víš, že __init__ máš, počítej podtržítka.
