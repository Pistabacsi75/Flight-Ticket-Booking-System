from abc import ABC, abstractmethod
from datetime import datetime


class Jarat(ABC):
    def __init__(self, jaratszam: str, indulasi_hely: str, celallomas: str, jegyar: float, indulas: datetime):
        self._jaratszam = jaratszam
        self._indulasi_hely = indulasi_hely
        self._celallomas = celallomas
        self._jegyar = jegyar
        self._indulas = indulas

    @property
    def jaratszam(self):
        return self._jaratszam

    @property
    def indulasi_hely(self):
        return self._indulasi_hely

    @property
    def celallomas(self):
        return self._celallomas

    @property
    def jegyar(self):
        return self._jegyar

    @property
    def indulas(self):
        return self._indulas

    @abstractmethod
    def jarat_tipus(self):
        pass


class BelfoldiJarat(Jarat):
    def jarat_tipus(self):
        return "Belföldi"


class NemzetkoziJarat(Jarat):
    def jarat_tipus(self):
        return "Nemzetközi"


class LegiTarsasag:
    def __init__(self, nev: str):
        self._nev = nev
        self._jarat_lista = []

    @property
    def nev(self):
        return self._nev

    @property
    def jaratok(self):
        return self._jarat_lista

    def jarat_hozzaadas(self, uj_jarat: Jarat):
        self._jarat_lista.append(uj_jarat)


class JegyFoglalas:
    def __init__(self, foglalo_nev: str, jarat: Jarat):
        self._utas_neve = foglalo_nev
        self._valasztott_jarat = jarat

    @property
    def foglalo_nev(self):
        return self._utas_neve

    @property
    def jarat(self):
        return self._valasztott_jarat