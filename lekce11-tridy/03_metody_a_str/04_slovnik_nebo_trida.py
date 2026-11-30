# ---------------------------------------------
#  Slovník, nebo třída?
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Záznam o hostovi z lekce 9 by šel napsat jako třída. Ale nemusí.
# Slovník stačí, když jsou to jen data, se kterými se nic zvláštního
# neděje:
host = {"jmeno": "Anna", "vek": 34, "darek": "dort"}
print(host["darek"])        # dort

# Třída se vyplatí, když k datům patří chování a pravidla. Účet má
# pravidlo, že do mínusu nejde, a operace vlož, vyber, převeď. Třída
# je drží pohromadě a každý účet má všechna data od začátku.
#
#     slovník       data bez pravidel; hledání podle klíče; počítání
#                   a skupiny jako v lekci 9
#     třída         data, se kterými pracuje pár funkcí, a pravidla,
#                   která musí platit vždycky
#
# Hranice není ostrá. Když zjistíš, že pořád píšeš funkce, které
# dostávají ten samý slovník jako první parametr, je to signál pro
# třídu.


# Na závěr se podívej na jiný druh účtu. Spořicí účet umí všechno, co
# běžný a navíc mu banka připisuje úrok:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def vloz(self, castka):
        self.zustatek += castka


class SporiciUcet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def vloz(self, castka):
        self.zustatek += castka

    def pripis_urok(self):
        self.zustatek += self.zustatek * 2 // 100


sporeni = SporiciUcet("Anna", 10000)
sporeni.pripis_urok()
print(sporeni)              # Účet Anna: 10200 Kč

# Funguje to. Jenže SporiciUcet je skoro celý opsaný z Ucet, nové je
# jen pripis_urok. Až budeš chtít změnit, jak se účet vypisuje, musíš
# to udělat na dvou místech. Jak napsat třídu, která převezme všechno
# od jiné a jen něco přidá, ukáže příští lekce.
