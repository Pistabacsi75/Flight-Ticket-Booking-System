# Repülőjegy-foglaló rendszer

Ez a projekt egy egyszerű, konzolos felületű repülőjegy-foglalási alkalmazás Python nyelven.  
A program objektumorientált szemlélettel modellezi a járatokat, a légitársaságot és az utasok foglalásait.

## A program célja

Az alkalmazás célja egy alapvető foglalási rendszer megvalósítása, amelyben a felhasználó:

- megtekintheti az elérhető járatokat,
- jegyet foglalhat egy kiválasztott járatra,
- törölhet meglévő foglalást,
- kilistázhatja az aktuális foglalásokat.

A rendszer induláskor előre megadott járatokat és foglalásokat tölt be JSON fájlokból.

## Főbb osztályok

A program több osztályra bontva kezeli az adatokat és a működést:

- `Jarat`: absztrakt alaposztály, amely a járatok közös adatait tartalmazza.
- `BelfoldiJarat`: belföldi járatok reprezentálására szolgáló osztály.
- `NemzetkoziJarat`: nemzetközi járatok kezelésére szolgáló osztály.
- `LegiTarsasag`: a légitársaság adatait és járatait tárolja.
- `JegyFoglalas`: egy konkrét utas foglalását írja le.
- `FoglalasiSzolgaltatas`: a foglalások kezeléséért felelős szolgáltatásosztály.

## Funkciók

A konzolos menüből az alábbi műveletek érhetők el:

1. Új jegyfoglalás létrehozása
2. Meglévő foglalás lemondása
3. Aktuális foglalások listázása
4. Kilépés a programból

## Adattárolás

A program két JSON fájlt használ:

- `jaratok.json`: az előre rögzített járatok adatai
- `foglalasok.json`: az induláskor betöltött foglalások

A program ezekből az állományokból olvassa be a kezdőadatokat.

## Projektfájlok

```text
main.py              # A program belépési pontja, konzolos menü
models.py            # Osztályok és adatmodellek
service.py           # Foglalási műveletek logikája
jaratok.json         # Járatok adatai
foglalasok.json      # Előre felvett foglalások
test_service.py      # Egységtesztek
README.md            # Projektleírás