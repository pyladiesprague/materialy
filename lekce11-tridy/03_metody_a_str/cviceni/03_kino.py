# Cvičení 3 – Metody a __str__
# Přepiš kód a soubor spusť (Run).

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


def vytvor_sal(rady, mist):
    sal = []
    for i in range(rady):
        rada = []
        for j in range(mist):
            rada.append(None)
        sal.append(rada)
    return sal


def zobraz(sal):
    cisla = "        "
    for misto in range(1, len(sal[0]) + 1):
        cisla += f"{misto} "
    print(cisla)

    for cislo_rady, rada in enumerate(sal, start=1):
        znaky = ""
        for jmeno in rada:
            if jmeno is None:
                znaky += ". "
            else:
                znaky += "X "
        print(f"řada {cislo_rady}  {znaky}")


def rezervuj(sal, rada, misto, jmeno):
    if sal[rada - 1][misto - 1] is not None:
        return False
    sal[rada - 1][misto - 1] = jmeno
    return True


def zrus(sal, rada, misto):
    if sal[rada - 1][misto - 1] is None:
        return False
    sal[rada - 1][misto - 1] = None
    return True


def pocet_volnych(sal):
    pocet = 0
    for rada in sal:
        for jmeno in rada:
            if jmeno is None:
                pocet += 1
    return pocet


sal = vytvor_sal(RAD, MIST)
rezervuj(sal, 2, 3, "Anna")
rezervuj(sal, 1, 1, "Petra")
zrus(sal, 1, 1)

zobraz(sal)
if not rezervuj(sal, 2, 3, "Jana"):
    print("Místo je obsazené.")
rezervuj(sal, 3, 5, "Eva")
print(f"Volných míst: {pocet_volnych(sal)}")
