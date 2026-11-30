# ---------------------------------------------
#  Objekty už znáš
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# V kině z minulé lekce jsi měla sál v jedné proměnné a vedle něj
# funkce, které s ním pracují: zobraz(sal), rezervuj(sal, ...). Python
# má na spojení dat a funkcí vlastní nástroj. Používáš ho od lekce 6:
jmeno = "pyladies"
print(jmeno.upper())        # PYLADIES

hoste = ["Anna", "Petra"]
hoste.append("Jana")
print(hoste)                # ['Anna', 'Petra', 'Jana']

# upper a append jsou metody. Metoda je funkce, která patří k hodnotě.
# Píše se za tečku a pracuje s hodnotou před tečkou: upper vrátí text
# jmeno velkými písmeny, append přidá jméno právě do seznamu hoste.
#
# Hodnotě, která má svoje data a svoje metody, se říká objekt.
# V Pythonu je objektem každá hodnota: text, číslo, seznam, slovník.


# Metody jsou pro všechny hodnoty stejného druhu společné. upper umí
# každý text. Data má ale každý text svoje:
print("ahoj".upper())       # AHOJ
print("kino".upper())       # KINO


# Jakého druhu hodnota je, řekne type() z lekce 7:
print(type(jmeno))          # <class 'str'>
print(type(hoste))          # <class 'list'>
print(type({"Anna": 34}))   # <class 'dict'>
print(type(5))              # <class 'int'>

# class znamená třída. Třída je popis jednoho druhu objektů: jaká data
# mají a co umí. str je třída všech textů, list třída všech seznamů.
# Každý jednotlivý text je objekt třídy str.


# Metody patří ke třídě. Text upper umí, seznam ne:
#
#     hoste.upper()
#     AttributeError: 'list' object has no attribute 'upper'
#
# Hláška říká: objekt třídy list nic jménem upper nemá. Tuhle hlášku
# v této lekci uvidíš často, i u tříd, které si napíšeš sama.


# int a str jsi od lekce 2 volala jako funkce. Jsou to třídy. Když
# třídu zavoláš, vytvoří nový objekt:
cislo = int("42")
print(type(cislo))          # <class 'int'>

# Python má třídy na text, čísla a seznamy. Účet v bance, sál v kině
# nebo nákupní košík v něm nejsou. Ty si napíšeš sama.
