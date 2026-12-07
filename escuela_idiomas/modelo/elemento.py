"""E04–E05. Clase base abstracta, capacidades (mixins) y subtipos.

Referencias: jerarquia05.py (especialización), jerarquia06.py (ABC),
jerarquia11.py y jerarquia12.py (herencia múltiple y colisión de métodos),
encapsulacion03.py (propiedad calculada), persona03.py (name mangling),
p10_match.py (``match``).
"""

from abc import abstractmethod
from typing import ClassVar

from .clave import Clave
from .contrato import Tarifable


class Curso(Tarifable):
    """Abstracción central: curso de idioma."""

    PREFIJO: ClassVar[str] = ""
    ESCALA: ClassVar[int]

    def __init__(self, nombre: str, precio_base: float, clave: str | None = None) -> None:

        if clave is None:
            self.__clave = Clave.siguiente(self.PREFIJO)
        else:
            if not Clave.es_valida(clave):
                raise ValueError("Formato de clave inválido")

            if not clave.startswith(self.PREFIJO + "-"):
                raise ValueError("Prefijo incorrecto")

            self.__clave = clave
            Clave.registrar(clave)

        self.nombre = nombre
        self.precio_base = precio_base

    @property
    def clave(self) -> str:
        """Identidad inmutable (solo lectura)."""
        return self.__clave

    @property
    def nombre(self) -> str:
        """Nombre descriptivo, no vacío."""
        # HECHO TODO E04: implementar `Curso.nombre`
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        if not valor.strip():
            raise ValueError("El nombre no puede estar vacío")

        if valor != valor.strip():
            raise ValueError("El nombre no puede iniciar ni terminar con espacios")

        if not any(c.isalpha() for c in valor):
            raise ValueError("El nombre debe contener al menos una letra.")
        self._nombre = valor.strip()

    @property
    def precio_base(self) -> float:
        """Precio base por día, estrictamente positivo."""
        # HECHO TODO E04: implementar `Curso.precio_base`
        return self._precio_base

    @precio_base.setter
    def precio_base(self, valor: float) -> None:
        # HECHO TODO E04: implementar `Curso.precio_base`

        if not Curso._es_convertible(valor, float) or not float(valor) > 0:
            raise ValueError("Precio inválido")
        self._precio_base = float(valor)

    @property
    def tipo(self) -> str:
        """Prefijo del subtipo (propiedad calculada)."""
        return self.PREFIJO

    def recargo(self) -> float:
        """Recargo por capacidades; la base no tiene ninguno."""
        return 0.0

    def factor(self) -> float:
        """Factor multiplicativo propio del subtipo.

        Depende del atributo distintivo del subtipo y de ``ESCALA``.
        """
        # HECHO TODO E05: implementar `Presencial.factor`
        # HECHO TODO E05: implementar `EnLinea.factor`
        # HECHO TODO E05: implementar `Intensivo.factor`
        # MEJORA: generalización del cálculo del factor en Curso.
        return 1 + self.redondear(self.valor_atributo() / self.ESCALA)

    @abstractmethod
    def valor_atributo(self) -> int:
        """Valor del atributo distintivo del subtipo (para persistencia)."""

    def _calcular(self, dias: int) -> float:
        """Tarifa del subtipo por ``dias`` (fórmula: §6 del DOCX, por deducir)."""
        # HECHO TODO E04: implementar `Curso._calcular`
        return Tarifable.redondear(self.precio_base * dias * self.factor() * (1 + self.recargo()))

    def copiar(self) -> "Curso":
        """Crea un objeto equivalente con clave NUEVA (identidad distinta)."""
        # HECHO TODO E05: implementar `Curso.copiar`
        return self.crear(self.tipo, self.nombre, self.precio_base, self.valor_atributo())

    @staticmethod
    def crear(prefijo: str, nombre: str, precio_base: float, valor: int, clave: str | None = None) -> "Curso":
        """Fábrica polimórfica: reconstruye el subtipo correcto según el prefijo.

        Raises:
            ValueError: si el prefijo no corresponde a ningún subtipo.
        """
        # HECHO TODO E05: implementar `Curso.crear`
        match prefijo:
            case "PRE":
                return Presencial(nombre, precio_base, valor, clave)
            case "LIN":
                return EnLinea(nombre, precio_base, valor, clave)
            case "INT":
                return Intensivo(nombre, precio_base, valor, clave)
            case _:
                raise ValueError("Tipo inválido")

    def __str__(self) -> str:
        return f"{self.clave} {self.nombre} (${self.precio_base:.2f}/día)"

    @staticmethod
    def _es_convertible(valor: str | int | float, tipo: type[int] | type[float]) -> bool:
        try:
            tipo(valor)
            return True
        except (ValueError, TypeError, OverflowError):
            return False


class Capacidad:
    """Raíz de las capacidades: termina la cadena cooperativa de ``super()``."""

    def recargo(self) -> float:
        """Recargo neutro."""
        return 0.0

    def etiquetas(self) -> list[str]:
        """Etiquetas acumuladas por la cadena de ``super()``."""
        return []


class Certificable(Capacidad):
    """Capacidad: incluye examen de certificación."""

    RECARGO: ClassVar[float] = 0.15
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        # HECHO TODO E05: implementar `Certificable.recargo`
        return Certificable.RECARGO + super().recargo()

    def etiquetas(self) -> list[str]:
        # HECHO TODO E05: implementar `Certificable.etiquetas`
        return ["certificable"] + super().etiquetas()


class ConMaterial(Capacidad):
    """Capacidad: incluye libro y plataforma."""

    RECARGO: ClassVar[float] = 0.07
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        # HECHO TODO E05: implementar `ConMaterial.recargo`
        return ConMaterial.RECARGO + super().recargo()

    def etiquetas(self) -> list[str]:
        # HECHO TODO E05: implementar `ConMaterial.etiquetas`
        return ["con_material"] + super().etiquetas()


class Presencial(Certificable, Curso):
    """Curso en aula. Atributo ``horas_semana`` (horas por semana) entre 2 y 20."""

    # HECHO TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)
    PREFIJO: ClassVar[str] = "PRE"
    ESCALA: ClassVar[int] = 20
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, horas_semana: int, clave: str | None = None) -> None:
        # HECHO TODO E05: implementar `Presencial.__init__`
        super().__init__(nombre, precio_base, clave)
        self.horas_semana = horas_semana

    @property
    def horas_semana(self) -> int:
        """horas por semana."""
        # HECHO TODO E05: implementar `Presencial.horas_semana`
        return self._horas_semana

    @horas_semana.setter
    def horas_semana(self, valor: int) -> None:
        # HECHO TODO E05: implementar `Presencial.horas_semana`
        if Curso._es_convertible(valor, int) and float(valor) == int(valor) and  2 <= int(valor) <= 20:
            self._horas_semana = valor
        else:
            raise ValueError("Las horas deben ser un número entero entre 2 y 20.")

    # HECHO TODO E05: implementar `Presencial.factor`
    # Factor propio del subtipo; depende de `horas_semana` y de `ESCALA`.
    # MEJORA: implementación generalizada en Curso.factor().

    def valor_atributo(self) -> int:
        # HECHO TODO E05: implementar `Presencial.valor_atributo`
        return self.horas_semana


class EnLinea(ConMaterial, Curso):
    """Curso en línea. Atributo ``sesiones`` (sesiones) entre 4 y 48."""

    # HECHO TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "LIN"
    ESCALA: ClassVar[int] = 48
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, sesiones: int, clave: str | None = None) -> None:
        # HECHO TODO E05: implementar `EnLinea.__init__`
        super().__init__(nombre, precio_base, clave)
        self.sesiones = sesiones

    @property
    def sesiones(self) -> int:
        """sesiones."""
        # HECHO TODO E05: implementar `EnLinea.sesiones`
        return self._sesiones

    @sesiones.setter
    def sesiones(self, valor: int) -> None:
        # HECHO TODO E05: implementar `EnLinea.sesiones`
        if Curso._es_convertible(valor, int) and float(valor) == int(valor) and 4 <= int(valor) <= 48:
            self._sesiones = int(valor)
        else:
            raise ValueError("Las sesiones deben ser un número entero entre 4 y 48.")

    # HECHO TODO E05: implementar `EnLinea.factor`
    # Factor propio del subtipo; depende de `sesiones` y de `ESCALA`.
    # MEJORA: implementación generalizada en Curso.factor().

    def valor_atributo(self) -> int:
        # HECHO TODO E05: implementar `EnLinea.valor_atributo`
        return self.sesiones


class Intensivo(Certificable, ConMaterial, Curso):
    """Curso intensivo. Atributo ``nivel_mcer`` (nivel MCER 1–6) entre 1 y 6."""

    # HECHO TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    PREFIJO: ClassVar[str] = "INT"
    ESCALA: ClassVar[int] = 6
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, nivel_mcer: int, clave: str | None = None) -> None:
        # HECHO TODO E05: implementar `Intensivo.__init__`
        super().__init__(nombre, precio_base, clave)
        self.nivel_mcer = nivel_mcer

    @property
    def nivel_mcer(self) -> int:
        """nivel MCER 1–6."""
        # HECHO TODO E05: implementar `Intensivo.nivel_mcer`
        return self._nivel_mcer

    @nivel_mcer.setter
    def nivel_mcer(self, valor: int) -> None:
        # HECHO TODO E05: implementar `Intensivo.nivel_mcer`
        if Curso._es_convertible(valor, int) and float(valor) == int(valor) and  1 <= valor <= 6:
            self._nivel_mcer =int(valor)
        else:
            raise ValueError("El nivel debe ser un número entero entre 1 y 6.")

    # HECHO TODO E05: implementar `Intensivo.factor`
    # Factor propio del subtipo; depende de `nivel_mcer` y de `ESCALA`.
    # MEJORA: implementación generalizada en Curso.factor().

    def valor_atributo(self) -> int:
        # HECHO TODO E05: implementar `Intensivo.valor_atributo`
        return self.nivel_mcer

    def recargo(self) -> float:
        """Colisión: ambas capacidades definen recargo(); resuélvela de forma explícita (regla: §6)."""
        # HECHO TODO E05: implementar `Intensivo.recargo`
        return ConMaterial.RECARGO + Certificable.RECARGO
