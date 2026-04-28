# main.py
# Konzolos kezelőfelület a repülőjegy-foglaló rendszerhez

import os

from models import LegiTarsasag
from service import FoglalasiSzolgaltatas


def jaratok_kiirasa(legitarsasag):
    print("Elérhető járatok:")

    for jarat in legitarsasag.jaratok:
        print(
            f"{jarat.jaratszam} - "
            f"{jarat.indulasi_hely} -> {jarat.celallomas} "
            f"({jarat.jarat_tipus()}) - "
            f"{jarat.jegyar} Ft - "
            f"{jarat.indulas.strftime('%Y-%m-%d %H:%M')}"
        )


def foglalasok_kiirasa(szolgaltatas):
    print("Aktuális foglalások:")

    if not szolgaltatas.foglalasok:
        print("Nincs rögzített foglalás.")
        return

    for foglalas in szolgaltatas.foglalasok:
        jarat = foglalas.jarat
        print(
            f"Név: {foglalas.foglalo_nev}, "
            f"Járat: {jarat.jaratszam}, "
            f"Útvonal: {jarat.indulasi_hely} -> {jarat.celallomas}, "
            f"Indulás: {jarat.indulas.strftime('%Y-%m-%d %H:%M')}"
        )


def main():
    foglalas_fajl = "foglalasok.json"
    jarat_fajl = "jaratok.json"

    if not os.path.exists(foglalas_fajl) or not os.path.exists(jarat_fajl):
        print("Hiányzik a jaratok.json vagy a foglalasok.json fájl.")
        return

    szolgaltatas = FoglalasiSzolgaltatas(LegiTarsasag("SkyLine Travel"))
    szolgaltatas.betoltes_fajlbol(foglalas_fajl, jarat_fajl)

    legitarsasag = szolgaltatas.legitarsasag

    print("A rendszer betöltötte az adatokat.")

    while True:
        print("\n--- Repülőjegy-foglaló menü ---")
        print("1. Új foglalás")
        print("2. Foglalás törlése")
        print("3. Foglalások megtekintése")
        print("0. Kilépés")

        valasztas = input("Választott művelet: ")

        if valasztas == "1":
            nev = input("Utas neve: ")

            jaratok_kiirasa(legitarsasag)

            jaratszam = input("Kiválasztott járatszám: ")

            try:
                ar = szolgaltatas.jegy_foglalasa(nev, jaratszam)
                print(f"A foglalás elkészült. Fizetendő összeg: {ar} Ft")
            except Exception as hiba:
                print(f"Hiba: {hiba}")

        elif valasztas == "2":
            nev = input("Utas neve: ")
            jaratszam = input("Járatszám: ")

            try:
                szolgaltatas.foglalas_lemondasa(nev, jaratszam)
                print("A foglalás törölve lett.")
            except Exception as hiba:
                print(f"Hiba: {hiba}")

        elif valasztas == "3":
            foglalasok_kiirasa(szolgaltatas)

        elif valasztas == "0":
            szolgaltatas.mentes_fajlba(foglalas_fajl, jarat_fajl)
            print("Az adatok mentése megtörtént. Kilépés.")
            break

        else:
            print("Érvénytelen menüpont.")


if __name__ == "__main__":
    main()