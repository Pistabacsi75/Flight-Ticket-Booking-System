# service.py
# Foglalások kezeléséhez tartozó üzleti logika

from datetime import datetime
import json

from models import JegyFoglalas, BelfoldiJarat, NemzetkoziJarat


class FoglalasiSzolgaltatas:
    def __init__(self, legitarsasag):
        self._legitarsasag = legitarsasag
        self._foglalasok = []

    @property
    def foglalasok(self):
        return self._foglalasok

    @property
    def legitarsasag(self):
        return self._legitarsasag

    def jegy_foglalasa(self, foglalo_nev: str, jaratszam: str):
        kivalasztott_jarat = None

        for jarat in self._legitarsasag.jaratok:
            if jarat.jaratszam == jaratszam:
                kivalasztott_jarat = jarat
                break

        if kivalasztott_jarat is None:
            raise ValueError("Nem található ilyen járatszámú járat.")

        if kivalasztott_jarat.indulas < datetime.now():
            raise ValueError("Erre a járatra már nem lehet foglalni.")

        uj_foglalas = JegyFoglalas(foglalo_nev, kivalasztott_jarat)
        self._foglalasok.append(uj_foglalas)

        return kivalasztott_jarat.jegyar

    def foglalas_lemondasa(self, foglalo_nev: str, jaratszam: str):
        torlendo_foglalas = None

        for foglalas in self._foglalasok:
            if foglalas.foglalo_nev == foglalo_nev and foglalas.jarat.jaratszam == jaratszam:
                torlendo_foglalas = foglalas
                break

        if torlendo_foglalas is None:
            raise ValueError("A megadott adatokkal nincs foglalás.")

        self._foglalasok.remove(torlendo_foglalas)
        return True

    def foglalasok_listazasa(self):
        return self._foglalasok

    def mentes_fajlba(self, foglalas_fajl: str, jarat_fajl: str):
        jaratok_adat = []

        for jarat in self._legitarsasag.jaratok:
            jaratok_adat.append({
                "jaratszam": jarat.jaratszam,
                "indulasi_hely": jarat.indulasi_hely,
                "celallomas": jarat.celallomas,
                "jegyar": jarat.jegyar,
                "tipus": jarat.jarat_tipus(),
                "indulas": jarat.indulas.strftime("%Y-%m-%dT%H:%M")
            })

        with open(jarat_fajl, "w", encoding="utf-8") as fajl:
            json.dump(jaratok_adat, fajl, ensure_ascii=False, indent=2)

        foglalasok_adat = []

        for foglalas in self._foglalasok:
            foglalasok_adat.append({
                "foglalo_nev": foglalas.foglalo_nev,
                "jaratszam": foglalas.jarat.jaratszam,
                "indulas": foglalas.jarat.indulas.strftime("%Y-%m-%dT%H:%M")
            })

        with open(foglalas_fajl, "w", encoding="utf-8") as fajl:
            json.dump(foglalasok_adat, fajl, ensure_ascii=False, indent=2)

    def betoltes_fajlbol(self, foglalas_fajl: str, jarat_fajl: str):
        with open(jarat_fajl, "r", encoding="utf-8") as fajl:
            jaratok_adat = json.load(fajl)

        self._legitarsasag.jaratok.clear()

        for adat in jaratok_adat:
            indulas = datetime.strptime(adat["indulas"], "%Y-%m-%dT%H:%M")

            if adat["tipus"] == "Belföldi":
                jarat = BelfoldiJarat(
                    adat["jaratszam"],
                    adat["indulasi_hely"],
                    adat["celallomas"],
                    adat["jegyar"],
                    indulas
                )
            else:
                jarat = NemzetkoziJarat(
                    adat["jaratszam"],
                    adat["indulasi_hely"],
                    adat["celallomas"],
                    adat["jegyar"],
                    indulas
                )

            self._legitarsasag.jarat_hozzaadas(jarat)

        with open(foglalas_fajl, "r", encoding="utf-8") as fajl:
            foglalasok_adat = json.load(fajl)

        self._foglalasok.clear()

        for adat in foglalasok_adat:
            indulas = datetime.strptime(adat["indulas"], "%Y-%m-%dT%H:%M")
            foglalt_jarat = None

            for jarat in self._legitarsasag.jaratok:
                if jarat.jaratszam == adat["jaratszam"] and jarat.indulas == indulas:
                    foglalt_jarat = jarat
                    break

            if foglalt_jarat is not None:
                self._foglalasok.append(JegyFoglalas(adat["foglalo_nev"], foglalt_jarat))