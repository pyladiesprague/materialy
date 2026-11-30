# Řešení cvičení 1 – Objekty a třídy
# Tvoje řešení může vypadat jinak, a to je v pořádku.

# Ke každému řádku dopiš do komentáře, jakou třídu podle tebe vypíše.
#    Pak soubor spusť a porovnej. Kde ses spletla, zjisti proč.
#    Některé názvy tříd jsi ještě neviděla. Zkus je odhadnout podle
#    toho, jakou hodnotu výraz vrátí.

print(type("5"))                    # str – v uvozovkách je to text
print(type(5))                      # int
print(type(5 / 2))                  # float – dělení vrací desetinné číslo
print(type(["Anna", "Petra"]))      # list
print(type(("Anna", 34)))           # tuple – n-tice
print(type("Anna Nová".split()))    # list – split vrací seznam
print(type(len("Anna")))            # int – len vrací číslo
print(type("42".isdigit()))         # bool – True a False mají svou třídu
print(type(None))                   # NoneType – None je taky objekt

# type ukazuje, co výraz vrací, ne co je v něm napsané. Proto je
# u split list a u len int.
