# ---------------------------------------------
#  Atributy
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Účet z minulé složky uměl jen vypsat podmínky a spočítat poplatek.
# Teď mu dáme data. Objekt si může nést vlastní proměnné. Říká se jim
# atributy a píšou se za tečku, stejně jako metody:
class Ucet:
    def vypis_podminky(self):
        print("Vedení účtu je zdarma. Do mínusu jít nejde.")


anna = Ucet()
anna.majitel = "Anna"
anna.zustatek = 1000

print(anna.majitel)         # Anna
print(anna.zustatek)        # 1000


# Každý objekt má svoje atributy. Metody jsou společné pro celou třídu,
# data má každý účet vlastní:
petra = Ucet()
petra.majitel = "Petra"
petra.zustatek = 250

print(petra.zustatek)       # 250
print(anna.zustatek)        # 1000

# Změna jednoho účtu ten druhý nezmění:
petra.zustatek = petra.zustatek + 100
print(petra.zustatek)       # 350
print(anna.zustatek)        # 1000


# Atribut je trochu jako klíč ve slovníku: anna.zustatek místo
# anna["zustatek"]. A stejný je i problém z minulé složky. Když atribut
# nikdo nenastavil, program spadne, až když ho čteš:
#
#     jana = Ucet()
#     print(jana.zustatek)
#     AttributeError: 'Ucet' object has no attribute 'zustatek'
#
# Účet bez zůstatku by neměl jít vůbec vytvořit. Jak to zařídit, ukáže
# soubor 03_init.py. Nejdřív ale metody, které s atributy pracují.
