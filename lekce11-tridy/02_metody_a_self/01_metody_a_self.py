# ---------------------------------------------
#  Metody a self
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Účet už má data. Teď ho naučíš s nimi pracovat. Metodu napíšeš jako
# funkci, odsazeně uvnitř třídy. Jako první parametr má self, stejně
# jako konstruktor:
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel
        self.zustatek = zustatek

    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")

    def vloz(self, castka):
        self.zustatek += castka

    def v_eurech(self, kurz):
        return self.zustatek / kurz


anna = Ucet("Anna", 1000)
petra = Ucet("Petra", 250)

# Metodu voláš přes tečku, jako upper:
anna.vypis()        # Anna: 1000 Kč
petra.vypis()       # Petra: 250 Kč

# __init__ je taky metoda. Jen ji nevoláš ty, volá ji Python při
# vytvoření objektu.


# Metoda vypis je napsaná jednou, a přesto pokaždé vypíše jiný účet.
# Když napíšeš anna.vypis(), Python dosadí za self objekt anna. Při
# petra.vypis() je self petra. self je vždycky objekt před tečkou.
#
# V konstruktoru byl self objekt, který se právě vytváří. Je to totéž:
# objekt, se kterým metoda pracuje.


# Stejně to funguje u metody, která účet mění. Při volání píšeš jen
# částku, self.zustatek je zůstatek toho účtu, na kterém metodu voláš:
anna.vloz(500)
anna.vypis()        # Anna: 1500 Kč
petra.vypis()       # Petra: 250 Kč


# Metoda může taky vracet výsledek, stejně jako funkce z lekce 5.
# v_eurech nic nevypíše, jen spočítá zůstatek v eurech a vrátí ho:
print(petra.v_eurech(25))       # 10.0
eura = anna.v_eurech(25)
print(f"Anna má {eura:.2f} €.")  # Anna má 60.00 €.


# Zápis s tečkou je zkratka. Stejně by šlo zavolat metodu přes třídu
# a objekt jí předat sama:
Ucet.vloz(petra, 100)
petra.vypis()       # Petra: 350 Kč

# Takhle se to nepíše, ale je z toho vidět, kam se objekt dostane:
# do prvního parametru, tedy do self. Proto má každá metoda self
# a proto ho při volání nepíšeš.
#
# Porovnej s funkcí vloz(ucet, castka) ze souboru
# 02_data_a_funkce_zvlast.py v minulé složce. Je to tatáž funkce, jen
# se první parametr jmenuje self a funkce je uvnitř třídy.


# Jméno self je dohoda. Python by vzal i jiné, ale každý, kdo čte kód
# v Pythonu, čeká self. Drž se ho.
