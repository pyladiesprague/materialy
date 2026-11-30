# ---------------------------------------------
#  Data a funkce zvlášť
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Celou lekci budeš pracovat s účtem v bance. Účet má majitele
# a zůstatek. Dají se na něj vkládat peníze a vybírat z něj, ale jen
# tolik, kolik na něm je.
#
# Se slovníkem z lekce 9 a funkcemi z lekce 5 ho napsat umíš:
def vloz(ucet, castka):
    ucet["zustatek"] += castka


def vyber(ucet, castka):
    if castka > ucet["zustatek"]:
        print("Na účtu není dost peněz.")
    else:
        ucet["zustatek"] -= castka


anna = {"majitel": "Anna", "zustatek": 1000}

vloz(anna, 500)
vyber(anna, 2000)           # Na účtu není dost peněz.
vyber(anna, 300)
print(anna["zustatek"])     # 1200


# Na konci lekce bude stejný účet vypadat takhle:
#
#     anna = Ucet("Anna", 1000)
#     anna.vloz(500)
#     anna.vyber(300)
#
# Co je na tom lepšího:
#
# - Účet i to, co s ním jde dělat, bude na jednom místě, ve třídě Ucet.
#   Teď leží funkce vloz a vyber vedle slovníku a jen ty víš, že k sobě
#   patří.
# - Každý účet bude mít majitele i zůstatek hned od vytvoření. Slovník
#   můžeš omylem vytvořit bez klíče "zustatek" a chyba se ukáže až
#   později, když funkce vyber spadne.
#
# Jak se taková třída píše, ukáže zbytek lekce.
