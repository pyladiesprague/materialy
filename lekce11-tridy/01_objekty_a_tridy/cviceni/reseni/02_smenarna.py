# Řešení cvičení 2 – Objekty a třídy
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Smenarna se dvěma metodami:
#    - na_eura dostane částku v korunách a vrátí ji v eurech,
#    - na_koruny dostane částku v eurech a vrátí ji v korunách.
#    Kurz je v konstantě KURZ.
#
#    Pak vytvoř směnárnu, zeptej se na částku v korunách a vypiš ji
#    v eurech na dvě desetinná místa. Když nezadá číslo, napiš to.
#    Nakonec vypiš, kolik korun je 100 eur.
#
#      Kolik korun? 1000
#      1000 Kč je 40.00 €.
#      100 € je 2500 Kč.

KURZ = 25


class Smenarna:
    def na_eura(self, koruny):
        return koruny / KURZ

    def na_koruny(self, eura):
        return eura * KURZ


smenarna = Smenarna()

odpoved = input("Kolik korun? ").strip()
if odpoved.isdigit():
    koruny = int(odpoved)
    print(f"{koruny} Kč je {smenarna.na_eura(koruny):.2f} €.")
else:
    print("To není číslo.")

print(f"100 € je {smenarna.na_koruny(100)} Kč.")
