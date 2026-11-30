# Řešení cvičení 5 – Metody a self
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Smenarna. Konstruktor dostane kurz, kolik korun stojí
#    jedno euro. Metody:
#    - na_eura dostane částku v korunách a vrátí ji v eurech,
#    - na_koruny dostane částku v eurech a vrátí ji v korunách.
#
#    Pak vytvoř směnárnu s kurzem 25, zeptej se na částku v korunách
#    a vypiš ji v eurech na dvě desetinná místa. Když nezadá číslo,
#    napiš to. Nakonec vypiš, kolik korun je 100 eur.
#
#      Kolik korun? 1000
#      1000 Kč je 40.00 €.
#      100 € je 2500 Kč.


class Smenarna:
    def __init__(self, kurz):
        self.kurz = kurz

    def na_eura(self, koruny):
        return koruny / self.kurz

    def na_koruny(self, eura):
        return eura * self.kurz


# Metoda může vracet výsledek jako každá funkce.
smenarna = Smenarna(25)

odpoved = input("Kolik korun? ").strip()
if odpoved.isdigit():
    koruny = int(odpoved)
    print(f"{koruny} Kč je {smenarna.na_eura(koruny):.2f} €.")
else:
    print("To není číslo.")

print(f"100 € je {smenarna.na_koruny(100)} Kč.")
