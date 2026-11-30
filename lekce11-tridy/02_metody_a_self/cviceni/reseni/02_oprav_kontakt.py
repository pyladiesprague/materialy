# Řešení cvičení 2 – Metody a self
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Třída Kontakt má v konstruktoru tři chyby. Spusť program, přečti
#    hlášku, oprav první chybu a spusť znovu. Tak dál, dokud nevypíše:
#
#      Anna Nová
#      777 123 456
#      Petra Malá
#      603 987 654


class Kontakt:
    # Chyba 1: _init_ s jedním podtržítkem Python sám nezavolá.
    # TypeError: Kontakt() takes no arguments
    #
    # Chyba 2: chybělo self. Python předal tři argumenty (nový objekt,
    # jméno a telefon), ale konstruktor měl místo jen pro dva.
    # TypeError: Kontakt.__init__() takes 2 positional arguments but 3 were given
    def __init__(self, jmeno, telefon):
        self.jmeno = jmeno
        # Chyba 3: bez self. se telefon do objektu neuložil, jen sám
        # do sebe. Program spadl až při čtení:
        # AttributeError: 'Kontakt' object has no attribute 'telefon'
        self.telefon = telefon


anna = Kontakt("Anna Nová", "777 123 456")
print(anna.jmeno)
print(anna.telefon)

petra = Kontakt("Petra Malá", "603 987 654")
print(petra.jmeno)
print(petra.telefon)
