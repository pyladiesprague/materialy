# ---------------------------------------------
#  První třída
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Třída začíná slovem class, za ním je název a dvojtečka. Metody jsou
# funkce napsané odsazeně uvnitř třídy:
class Ucet:
    def vypis_podminky(self):
        print("Vedení účtu je zdarma. Do mínusu jít nejde.")

    def poplatek_za_vybery(self, pocet):
        return pocet * 30


# Slovo self v závorce ber zatím jako povinné. Každá metoda ho má jako
# první parametr. Co v něm je, vysvětlí další složka.


# Třída sama je jen popis. Objekt podle ní vytvoříš tak, že třídu
# zavoláš, jako int("42"):
anna = Ucet()

# Metodu voláš přes tečku, stejně jako upper:
anna.vypis_podminky()       # Vedení účtu je zdarma. Do mínusu jít nejde.

# Objektu vytvořenému podle třídy se říká instance. anna je instance
# třídy Ucet.


# Podle jedné třídy vytvoříš objektů, kolik chceš. Každý umí to, co
# popisuje třída:
petra = Ucet()
petra.vypis_podminky()      # Vedení účtu je zdarma. Do mínusu jít nejde.

print(type(petra))          # <class '__main__.Ucet'>

# __main__ znamená, že třída vznikla v tvém programu, ne v Pythonu.


# Metoda může mít další parametry a vracet výsledek jako každá funkce.
# Výběr z cizího bankomatu stojí 30 Kč, poplatek_za_vybery spočítá,
# kolik zaplatíš za několik výběrů:
print(anna.poplatek_za_vybery(3))   # 90

# Při volání píšeš jen pocet. Za self Python dosadí objekt sám.


# Názvy tříd začínají velkým písmenem. Má-li název víc slov, začíná
# velkým písmenem každé: SporiciUcet. Názvy objektů a metod se píšou
# malými písmeny s podtržítkem, jako proměnné a funkce.
# str, int a list jsou malými písmeny jen z historických důvodů.
