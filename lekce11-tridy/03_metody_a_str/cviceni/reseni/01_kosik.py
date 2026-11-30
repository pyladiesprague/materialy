# Řešení cvičení 1 – Metody a __str__
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Napiš třídu Kosik pro nákupní košík v e-shopu:
#    - nový košík je prázdný: atribut polozky je prázdný seznam,
#    - metoda pridej dostane název a cenu a přidá do seznamu n-tici
#      (nazev, cena),
#    - metoda celkem vrátí součet cen,
#    - __str__ vrátí každou položku na vlastním řádku a pod nimi součet.
#      Řádky spoj pomocí \n z lekce 6. U prázdného košíku vrátí
#      "Košík je prázdný."
#
#    Vypiš prázdný košík, pak do něj přidej tři věci a vypiš ho znovu:
#
#      Košík je prázdný.
#      rohlík: 3 Kč
#      mléko: 25 Kč
#      máslo: 60 Kč
#      Celkem: 88 Kč


class Kosik:
    def __init__(self):
        self.polozky = []

    def pridej(self, nazev, cena):
        self.polozky.append((nazev, cena))

    def celkem(self):
        soucet = 0
        for nazev, cena in self.polozky:
            soucet += cena
        return soucet

    def __str__(self):
        if len(self.polozky) == 0:
            return "Košík je prázdný."

        # Text se skládá po řádcích. \n je nový řádek z lekce 6.
        text = ""
        for nazev, cena in self.polozky:
            text += f"{nazev}: {cena} Kč\n"
        # __str__ volá jinou metodu téhož objektu přes self.
        text += f"Celkem: {self.celkem()} Kč"
        return text


kosik = Kosik()
print(kosik)

kosik.pridej("rohlík", 3)
kosik.pridej("mléko", 25)
kosik.pridej("máslo", 60)
print(kosik)
