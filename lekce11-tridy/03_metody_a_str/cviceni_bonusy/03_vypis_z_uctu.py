# Bonus 3 – Metody a __str__
# Doplň kód pod zadání a soubor spusť (Run).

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
