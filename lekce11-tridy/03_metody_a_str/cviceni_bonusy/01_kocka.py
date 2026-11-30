# Bonus 1 – Metody a __str__
# Doplň kód pod zadání a soubor spusť (Run).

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
