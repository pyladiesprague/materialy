# Řešení cvičení 3 – Objekty a třídy
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Kostka s metodou hod, která vrátí náhodné číslo od 1
#    do 6. Jak se losuje, víš z lekce 4.
#
#    Pak vytvoř kostku a házej, dokud nepadne šestka. Vypisuj každý hod
#    a nakonec, kolik hodů to trvalo.
#
#      Padlo 3.
#      Padlo 1.
#      Padlo 6.
#      Šestka padla na 3. hod.

from random import randrange


class Kostka:
    def hod(self):
        return randrange(1, 7)


kostka = Kostka()

pocet = 0
cislo = 0
while cislo != 6:
    cislo = kostka.hod()
    pocet += 1
    print(f"Padlo {cislo}.")

print(f"Šestka padla na {pocet}. hod.")
