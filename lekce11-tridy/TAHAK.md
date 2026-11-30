# Tahák – Lekce 11: Třídy

Rychlý přehled toho, co jsme se naučili. Klidně si ho vytiskni na A4.

## Objekty už znáš

```python
"pyladies".upper()          # metoda patří k hodnotě, píše se za tečku
hoste.append("Jana")
type("ahoj")                # <class 'str'>   třída = druh objektu
int("42")                   # zavolání třídy vytvoří nový objekt
```

Každá hodnota je objekt. Třída popisuje, jaká data objekty mají a co
umí. Jeden objekt podle třídy se jmenuje instance.

## Třída

```python
class Ucet:
    def __init__(self, majitel, zustatek=0):
        self.majitel = majitel          # atribut = data objektu
        self.zustatek = zustatek

    def __str__(self):
        return f"Účet {self.majitel}: {self.zustatek} Kč"

    def muze_vybrat(self, castka):
        return self.zustatek >= castka

    def vyber(self, castka):
        if self.muze_vybrat(castka):    # jiná metoda téhož objektu
            self.zustatek -= castka
        else:
            print("Na účtu není dost peněz.")


anna = Ucet("Anna", 1000)       # Python zavolá konstruktor __init__
anna.vyber(300)                 # self je anna
print(anna)                     # Účet Anna: 700 Kč   Python zavolá __str__
anna.zustatek                   # 700
```

- Název třídy velkým písmenem: `Ucet`, `SporiciUcet`.
- Každá metoda má jako první parametr `self`. Při volání ho nepíšeš,
  Python za něj dosadí objekt před tečkou.
- Uvnitř metody je atribut vždycky `self.zustatek`, metoda
  `self.muze_vybrat(...)`.
- `__init__` je konstruktor: připraví data nového objektu. V něm je
  `self` objekt, který se právě vytváří. Atribut nemusí přijít
  z parametru: `self.polozky = []`.
- `__str__` text **vrací**, nevypisuje.
- Data objektu měň jeho metodami. Python ti `anna.zustatek = -5000`
  nezakáže, ale obejdeš tím pravidla třídy.

## Objekty v seznamu

```python
ucty = [Ucet("Anna", 1000), Ucet("Petra", 250)]

for ucet in ucty:
    print(ucet)
    celkem += ucet.zustatek
```

Seznam drží ty samé objekty, ne kopie. Metoda zavolaná na `ucty[0]`
změní účet, ať se k němu dostaneš jakkoli.

## Slovník, nebo třída?

- **slovník:** jen data, bez pravidel (záznam o hostovi, ceník)
- **třída:** k datům patří funkce a pravidla, která musí platit
  (účet, sál v kině, košík)

Když píšeš funkce, které všechny dostávají ten samý slovník jako první
parametr, je to signál pro třídu.

## Časté chyby

| Hláška | Co se většinou stalo |
|---|---|
| `takes 0 positional arguments but 1 was given` | metodě chybí `self` v závorce |
| `NameError: name 'zustatek' is not defined` | v metodě chybí `self.` před atributem nebo metodou |
| `__init__() missing 1 required positional argument` | při vytvoření objektu chybí argument |
| `Ucet() takes no arguments` | `__init__` je napsaný špatně, třeba `_init_` s jedním podtržítkem |
| `AttributeError: 'Ucet' object has no attribute 'zustatk'` | překlep v názvu, nebo atribut nikdo nenastavil |
| `<__main__.Ucet object at 0x...>` | třída nemá `__str__` |
| `__str__ returned non-string (type NoneType)` | v `__str__` je `print` místo `return` |
