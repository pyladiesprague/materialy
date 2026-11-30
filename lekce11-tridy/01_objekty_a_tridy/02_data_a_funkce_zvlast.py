# ---------------------------------------------
#  Data a funkce zvlášť
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Celou lekci budeš pracovat s účtem v bance. Účet má majitele
# a zůstatek. Dají se na něj vkládat peníze a vybírat z něj, ale jen
# tolik, kolik na něm je.
#
# Se slovníkem z lekce 9 a funkcemi z lekce 5 to už napsat umíš:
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

# Funguje to. Že data a funkce patří k sobě, ale víš jen ty.


# Funkce vyber pozná účet podle toho, že má klíč "zustatek". Slovník
# účtu ale můžeš vytvořit kdekoli v programu, a když v něm klíč chybí:
#
#     petra = {"majitel": "Petra"}
#     vyber(petra, 100)
#     KeyError: 'zustatek'
#
# Spadne to až ve funkci vyber, daleko od místa, kde slovník vznikl.
# Hledala bys, kde se zůstatek ztratil.


# A co všechno se dá s účtem dělat? Napíšeš anna a tečku a VS Code ti
# nabídne metody slovníku: keys, values, pop. O vloz a vyber neví.
# Ty najdeš, jen když projdeš celý program.


# Třída tohle spojí. V popisu účtu bude, jaká data má (majitel,
# zůstatek) a co umí (vlož, vyber). Každý účet bude mít všechna data
# hned od začátku a metody budeš volat jako upper:
#
#     anna.vloz(500)
#     anna.vyber(300)
#
# Ve zbytku lekce tuhle třídu napíšeš.
