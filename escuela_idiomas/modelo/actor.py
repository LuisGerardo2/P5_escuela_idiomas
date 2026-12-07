"""E06. Actor del dominio y jerarquía de niveles.

Referencias: construccion08.py (Singleton con ``__new__``), jerarquia07.py
(polimorfismo sobre una ABC), construccion09.py (constructor alternativo con
@classmethod), persona04.py (privado + propiedad de solo lectura).
"""

import re
from abc import ABC, abstractmethod
from typing import ClassVar

from .clave import Clave


class Nivel(ABC):
    """Nivel del alumno; cada subclase es un Singleton con su descuento."""

    NOMBRE: ClassVar[str] = ""
    _instancia: ClassVar["Nivel | None"] = None

    def __new__(cls) -> "Nivel":
        """Devuelve siempre la misma instancia por subclase (construccion08.py)."""
        # HECHO TODO E06: implementar `Nivel.__new__`
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

    @abstractmethod
    def descuento(self) -> float:
        """Fracción de descuento (0.0 a 1.0)."""

    @staticmethod
    def desde_nombre(nombre: str) -> "Nivel":
        """Fábrica: ``"BASICO"``, ``"PLATA"`` u ``"ORO"`` → instancia única."""
        # HECHO TODO E06: implementar `Nivel.desde_nombre`
        match nombre.strip().upper():
            case "BASICO":
                return Basico()
            case "PLATA":
                return Plata()
            case "ORO":
                return Oro()
            case _:
                raise ValueError("Nivel inválido")

    def __str__(self) -> str:
        return self.NOMBRE


class Basico(Nivel):
    """Sin descuento."""

    NOMBRE = "BASICO"
    _instancia = None

    def descuento(self) -> float:
        # HECHO TODO E06: implementar `Basico.descuento`
        return 0.0


class Plata(Nivel):
    """Nivel intermedio."""

    NOMBRE = "PLATA"
    _instancia = None

    def descuento(self) -> float:
        # HECHO TODO E06: implementar `Plata.descuento`
        return 0.05


class Oro(Nivel):
    """Nivel superior."""

    NOMBRE = "ORO"
    _instancia = None

    def descuento(self) -> float:
        # HECHO TODO E06: implementar `Oro.descuento`
        return 0.1


class Alumno:
    """Actor del dominio: persona inscrita."""

    PREFIJO: ClassVar[str] = "ALU"

    def __init__(
        self, nombre: str, correo: str, nivel: Nivel | None = None, clave: str | None = None
    ) -> None:
        """Nivel por omisión: ``Basico()``."""
        # HECHO TODO E06: implementar `Alumno.__init__`
        self.nombre = nombre
        self.correo = correo
        self.nivel = nivel if nivel is not None else Basico()
        self.__clave = clave if clave is not None else Clave.siguiente(self.PREFIJO)
        Clave.registrar(self.__clave)

    @classmethod
    def desde_texto(cls, texto: str) -> "Alumno":
        """Constructor alternativo: ``"Nombre;correo;NIVEL"``."""
        # HECHO TODO E06: implementar `Alumno.desde_texto`
        partes = texto.split(";")
        if len(partes) != 3:
            raise ValueError("Formato inválido")
        return Alumno(partes[0], partes[1], Nivel.desde_nombre(partes[2]))

    @property
    def clave(self) -> str:
        # HECHO TODO E06: implementar `Alumno.clave`
        return self.__clave

    @property
    def nombre(self) -> str:
        # HECHO TODO E06: implementar `Alumno.nombre`
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        # HECHO TODO E06: implementar `Alumno.nombre`
        if not valor.strip():
            raise ValueError("El nombre no puede estar vacío")

        if valor != valor.strip():
            raise ValueError("El nombre no puede iniciar ni terminar con espacios")

        if any(c.isdigit() for c in valor):
            raise ValueError("El nombre no puede contener números")

        self._nombre = valor

    @property
    def correo(self) -> str:
        # HECHO TODO E06: implementar `Alumno.correo`
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        # HECHO TODO E06: implementar `Alumno.correo`
        valor = valor.strip()

        if not re.fullmatch(r"[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+", valor):
            raise ValueError("Correo electrónico inválido")

        self._correo = valor

    @property
    def nivel(self) -> Nivel:
        # HECHO TODO E06: implementar `Alumno.nivel`
        return self._nivel

    @nivel.setter
    def nivel(self, valor: Nivel) -> None:
        # HECHO TODO E06: implementar `Alumno.nivel`
        if not isinstance(valor, Nivel):
            raise ValueError("Nivel inválido")

        self._nivel = valor

    def descuento(self) -> float:
        """Delegación en el nivel (polimorfismo)."""
        # HECHO TODO E06: implementar `Alumno.descuento`
        return self._nivel.descuento()

    def __str__(self) -> str:
        return f"{self.clave} {self.nombre} [{self.nivel}]"
