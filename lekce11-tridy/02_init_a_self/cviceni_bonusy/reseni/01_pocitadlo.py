# Řešení bonusu 1 – __init__ a self
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# U vchodu do sálu stojí pořadatelka s počítadlem. Napiš třídu
#    Pocitadlo:
#    - __init__ dostane kapacitu sálu, lidí uvnitř je na začátku 0,
#    - metoda prisel přičte jednoho člověka. Když je plno, nepřičte nic
#      a napíše "Plno, dál nikoho nepouštěj.",
#    - metoda odesel jednoho odečte, ale nikdy pod nulu,
#    - metoda vypis vypíše, kolik lidí je uvnitř a kolik míst zbývá.
#
#    Vyzkoušej ho na sále s kapacitou 3: přijdou tři lidi, výpis, přijde
#    čtvrtý, jeden odejde, výpis, odejdou tři, výpis.
#
#      Uvnitř 3, volno 0.
#      Plno, dál nikoho nepouštěj.
#      Uvnitř 2, volno 1.
#      Uvnitř 0, volno 3.


class Pocitadlo:
    def __init__(self, kapacita):
        self.kapacita = kapacita
        self.uvnitr = 0

    def prisel(self):
        if self.uvnitr == self.kapacita:
            print("Plno, dál nikoho nepouštěj.")
        else:
            self.uvnitr += 1

    def odesel(self):
        if self.uvnitr > 0:
            self.uvnitr -= 1

    def vypis(self):
        print(f"Uvnitř {self.uvnitr}, volno {self.kapacita - self.uvnitr}.")


sal = Pocitadlo(3)

for i in range(3):
    sal.prisel()
sal.vypis()

sal.prisel()
sal.odesel()
sal.vypis()

# Uvnitř jsou dva, odejít se pokusí tři. Třetí odchod nic neudělá.
for i in range(3):
    sal.odesel()
sal.vypis()
