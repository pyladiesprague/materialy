# ---------------------------------------------
#  self je objekt před tečkou
# ---------------------------------------------
# Spusť soubor a porovnej výsledky.

# Metoda potřebuje vědět, se kterým účtem má pracovat. Na to je self:
class Ucet:
    def vypis(self):
        print(f"{self.majitel}: {self.zustatek} Kč")

    def vloz(self, castka):
        self.zustatek += castka


anna = Ucet()
anna.majitel = "Anna"
anna.zustatek = 1000

petra = Ucet()
petra.majitel = "Petra"
petra.zustatek = 250

anna.vypis()        # Anna: 1000 Kč
petra.vypis()       # Petra: 250 Kč

# Metoda je napsaná jednou, a přesto pokaždé vypíše jiný účet. Když
# napíšeš anna.vypis(), Python dosadí za self objekt anna. Při
# petra.vypis() je self petra. self je vždycky objekt před tečkou.


# Stejně to funguje u metody, která účet mění. self.zustatek je
# zůstatek toho účtu, na kterém metodu voláš:
anna.vloz(500)
anna.vypis()        # Anna: 1500 Kč
petra.vypis()       # Petra: 250 Kč


# Zápis s tečkou je zkratka. Stejně by šlo zavolat metodu přes třídu
# a objekt jí předat sama:
Ucet.vloz(petra, 100)
petra.vypis()       # Petra: 350 Kč

# Takhle se to nepíše, ale je z toho vidět, kam se objekt dostane:
# do prvního parametru, tedy do self. Proto má každá metoda self
# a proto ho při volání nepíšeš.
#
# Porovnej s funkcí vloz(ucet, castka) ze souboru 02_data_a_funkce_zvlast.py
# v minulé složce. Je to tatáž funkce, jen se první parametr jmenuje self
# a funkce je uvnitř třídy.


# Jméno self je dohoda. Python by vzal i jiné, ale každý, kdo čte kód
# v Pythonu, čeká self. Drž se ho.
