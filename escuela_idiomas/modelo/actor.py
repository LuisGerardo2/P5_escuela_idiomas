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
    """Nivel del alumno; cada subclase es un Singleton con su descuento.

    Define el comportamiento común de los niveles y permite obtener
    sus descuentos de manera polimórfica.
    """

    # Nombre que identifica al nivel.
    NOMBRE: ClassVar[str] = ""

    # Almacena la instancia única del nivel.
    _instancia: ClassVar["Nivel | None"] = None

    def __new__(cls) -> "Nivel":
        """Devuelve siempre la misma instancia por subclase (construccion08.py).

        Si no existe una instancia, la crea y almacena.
        En caso contrario, reutiliza la instancia existente.
        """
        # HECHO TODO E06: implementar `Nivel.__new__`
        if cls._instancia is None:
            cls._instancia = super().__new__(cls)
        return cls._instancia

    @abstractmethod
    def descuento(self) -> float:
        """Fracción de descuento (0.0 a 1.0).

        Cada subclase debe implementar su propio descuento.
        """

    @staticmethod
    def desde_nombre(nombre: str) -> "Nivel":
        """Fábrica: ``"BASICO"``, ``"PLATA"`` u ``"ORO"`` → instancia única.

        Permite obtener la instancia del nivel correspondiente a partir
        de su nombre, facilitando su recuperación desde la persistencia.
        """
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
        """Devuelve el nombre como representación textual del nivel."""
        return self.NOMBRE


class Basico(Nivel):
    """Sin descuento."""

    NOMBRE = "BASICO"

    # Cada nivel mantiene su propia instancia.
    _instancia = None

    def descuento(self) -> float:
        """Devuelve el descuento correspondiente al nivel básico (0 %)."""
        # HECHO TODO E06: implementar `Basico.descuento`
        return 0.0


class Plata(Nivel):
    """Nivel intermedio."""

    NOMBRE = "PLATA"

    # Cada nivel mantiene su propia instancia.
    _instancia = None

    def descuento(self) -> float:
        """Devuelve el descuento correspondiente al nivel plata (5 %)."""
        # HECHO TODO E06: implementar `Plata.descuento`
        return 0.05


class Oro(Nivel):
    """Nivel superior."""

    NOMBRE = "ORO"

    # Cada nivel mantiene su propia instancia.
    _instancia = None

    def descuento(self) -> float:
        """Devuelve el descuento correspondiente al nivel oro (10 %)."""
        # HECHO TODO E06: implementar `Oro.descuento`
        return 0.1


class Alumno:
    """Actor del dominio: persona inscrita.

    Almacena los datos del alumno y mantiene una referencia al nivel
    del cual obtiene su descuento.
    """

    # Prefijo utilizado para generar las claves de los alumnos.
    PREFIJO: ClassVar[str] = "ALU"

    def __init__(
        self, nombre: str, correo: str, nivel: Nivel | None = None, clave: str | None = None
    ) -> None:
        """Nivel por omisión: ``Basico()``.

        Inicializa los datos del alumno mediante sus propiedades
        para aplicar las validaciones correspondientes.
        """
        # HECHO TODO E06: implementar `Alumno.__init__`
        self.nombre = nombre
        self.correo = correo
        self.nivel = nivel if nivel is not None else Basico()

        # Genera una clave nueva o conserva la proporcionada.
        self.__clave = clave if clave is not None else Clave.siguiente(self.PREFIJO)

        # Actualiza el contador para evitar generar claves repetidas.
        Clave.registrar(self.__clave)

    @classmethod
    def desde_texto(cls, texto: str) -> "Alumno":
        """Constructor alternativo: ``"Nombre;correo;NIVEL"``.

        Separa los datos mediante punto y coma y obtiene el nivel
        correspondiente para crear una instancia de Alumno.
        """
        # HECHO TODO E06: implementar `Alumno.desde_texto`
        partes = texto.split(";")
        if len(partes) != 3:
            raise ValueError("Formato inválido")
        return Alumno(partes[0], partes[1], Nivel.desde_nombre(partes[2]))

    @property
    def clave(self) -> str:
        """Identidad del alumno, de solo lectura."""
        # HECHO TODO E06: implementar `Alumno.clave`
        return self.__clave

    @property
    def nombre(self) -> str:
        """Devuelve el nombre del alumno."""
        # HECHO TODO E06: implementar `Alumno.nombre`
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Valida que el nombre no esté vacío, no contenga números
        ni tenga espacios al inicio o al final.
        """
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
        """Devuelve el correo electrónico del alumno."""
        # HECHO TODO E06: implementar `Alumno.correo`
        return self._correo

    @correo.setter
    def correo(self, valor: str) -> None:
        """Elimina los espacios de los extremos y valida el formato
        del correo mediante una expresión regular.
        """
        # HECHO TODO E06: implementar `Alumno.correo`
        valor = valor.strip()

        if not re.fullmatch(r"[^\s@]+@[^\s@.]+(?:\.[^\s@.]+)+", valor):
            raise ValueError("Correo electrónico inválido")

        self._correo = valor

    @property
    def nivel(self) -> Nivel:
        """Devuelve el nivel asociado al alumno."""
        # HECHO TODO E06: implementar `Alumno.nivel`
        return self._nivel

    @nivel.setter
    def nivel(self, valor: Nivel) -> None:
        """Valida que el objeto pertenezca a la jerarquía de Nivel.

        Los alumnos pueden compartir una misma instancia de Nivel,
        representando una relación de agregación.
        """
        # HECHO TODO E06: implementar `Alumno.nivel`
        if not isinstance(valor, Nivel):
            raise ValueError("Nivel inválido")

        self._nivel = valor

    def descuento(self) -> float:
        """Delegación en el nivel (polimorfismo).

        Permite obtener el descuento sin conocer el tipo concreto
        del nivel asociado al alumno.
        """
        # HECHO TODO E06: implementar `Alumno.descuento`
        return self._nivel.descuento()

    def __str__(self) -> str:
        """Representación textual del alumno con su clave, nombre y nivel."""
        return f"{self.clave} {self.nombre} [{self.nivel}]"
