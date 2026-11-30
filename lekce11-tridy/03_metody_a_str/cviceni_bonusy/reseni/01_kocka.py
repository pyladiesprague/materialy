# Řešení bonusu 1 – Metody a __str__
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Kočky a koťátka jsou klasický příklad, na kterém se třídy učí v řadě
#    materiálů. Kočka má devět životů. Napiš třídu Kocka:
#    - __init__ dostane jméno, životů je na začátku 9,
#    - metoda je_ziva vrátí True, když má kočka aspoň jeden život,
#    - metoda uber_zivot ubere jeden život. Mrtvé kočce už nic neubere
#      a napíše "Mrtvou kočku už nic nebolí.",
#    - metoda snez dostane jídlo. Ryba vrátí jeden život, ale nikdy víc
#      než 9 a mrtvé kočce ne,
#    - __str__ vrátí jméno a počet životů, u mrtvé kočky "Mourek (mrtvá)".
#
#    Vyzkoušej to:
#
#      Mourek: 9 životů
#      Mourek: 7 životů
#      Mourek: 8 životů
#      Mourek: 8 životů
#      Mourek (mrtvá)
#      Mrtvou kočku už nic nebolí.
#
#    Ubraly se dva životy, ryba jeden vrátila, myš nic. Pak kočka osmkrát
#    přišla o život a umřela. Další rána už nic neubrala.

MAX_ZIVOTU = 9


class Kocka:
    def __init__(self, jmeno):
        self.jmeno = jmeno
        self.zivoty = MAX_ZIVOTU

    def __str__(self):
        if not self.je_ziva():
            return f"{self.jmeno} (mrtvá)"
        return f"{self.jmeno}: {self.zivoty} životů"

    def je_ziva(self):
        return self.zivoty > 0

    def uber_zivot(self):
        if self.je_ziva():
            self.zivoty -= 1
        else:
            print("Mrtvou kočku už nic nebolí.")

    def snez(self, jidlo):
        if jidlo == "ryba" and self.je_ziva() and self.zivoty < MAX_ZIVOTU:
            self.zivoty += 1


mourek = Kocka("Mourek")
print(mourek)

mourek.uber_zivot()
mourek.uber_zivot()
print(mourek)

mourek.snez("ryba")
print(mourek)

mourek.snez("myš")
print(mourek)

for i in range(8):
    mourek.uber_zivot()
print(mourek)

mourek.uber_zivot()
