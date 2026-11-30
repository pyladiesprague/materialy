# Řešení bonusu 3 – Metody a __str__
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Banka posílá výpis z účtu. Napiš třídu Ucet, která si pamatuje
#    každý pohyb:
#    - __init__ dostane majitele, zůstatek je 0 a pohyby prázdný seznam,
#    - vloz a vyber mění zůstatek jako v souboru 01_metody_hlidaji.py
#      a každý povedený pohyb přidají do seznamu: vklad jako kladné
#      číslo, výběr jako záporné. Nepovedený výběr se do výpisu nezapíše,
#    - metoda vypis_pohyby vypíše pohyby a zůstatek.
#
#      Na účtu není dost peněz.
#      Výpis účtu Anna
#        +1000 Kč
#        -300 Kč
#        +50 Kč
#      Zůstatek: 750 Kč
#
#    Anna vloží 1000, vybere 300, zkusí vybrat 5000 a vloží 50.
#    Znaménko + před kladným číslem vypíše f-string {castka:+}.


class Ucet:
    def __init__(self, majitel):
        self.majitel = majitel
        self.zustatek = 0
        self.pohyby = []

    def muze_vybrat(self, castka):
        return self.zustatek >= castka

    def vloz(self, castka):
        if castka <= 0:
            print("Vložit jde jen kladnou částku.")
        else:
            self.zustatek += castka
            self.pohyby.append(castka)

    def vyber(self, castka):
        if self.muze_vybrat(castka):
            self.zustatek -= castka
            self.pohyby.append(-castka)
        else:
            print("Na účtu není dost peněz.")

    def vypis_pohyby(self):
        print(f"Výpis účtu {self.majitel}")
        for castka in self.pohyby:
            print(f"  {castka:+} Kč")
        print(f"Zůstatek: {self.zustatek} Kč")


anna = Ucet("Anna")
anna.vloz(1000)
anna.vyber(300)
anna.vyber(5000)
anna.vloz(50)
anna.vypis_pohyby()
