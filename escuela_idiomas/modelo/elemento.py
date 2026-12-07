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
    """Abstracción central: curso de idioma.

    Define los atributos y comportamientos comunes de los cursos,
    evitando repetir su implementación en cada subtipo.
    """

    # Identifica el tipo de curso y determina el prefijo de su clave.
    PREFIJO: ClassVar[str] = ""

    # Constante definida por cada subtipo para calcular su factor.
    ESCALA: ClassVar[int]

    def __init__(self, nombre: str, precio_base: float, clave: str | None = None) -> None:
        """Inicializa los atributos comunes de un curso.

        Genera una clave cuando se crea un curso nuevo o conserva
        la proporcionada cuando se recupera un curso existente.
        """

        if clave is None:
            self.__clave = Clave.siguiente(self.PREFIJO)
        else:
            if not Clave.es_valida(clave):
                raise ValueError("Formato de clave inválido")

            if not clave.startswith(self.PREFIJO + "-"):
                raise ValueError("Prefijo incorrecto")

            self.__clave = clave

            # Actualiza el contador para evitar generar claves repetidas.
            Clave.registrar(clave)

        # Se utilizan las propiedades para aplicar sus validaciones.
        self.nombre = nombre
        self.precio_base = precio_base

    @property
    def clave(self) -> str:
        """Identidad inmutable (solo lectura).

        No cuenta con setter para evitar que se modifique la identidad
        del curso después de su creación.
        """
        return self.__clave

    @property
    def nombre(self) -> str:
        """Nombre descriptivo, no vacío."""
        # HECHO TODO E04: implementar `Curso.nombre`
        return self._nombre

    @nombre.setter
    def nombre(self, valor: str) -> None:
        """Valida que el nombre no esté vacío y contenga al menos una letra.

        Elimina los espacios al inicio y al final antes de almacenarlo.
        """
        if not valor.strip():
            raise ValueError("El nombre no puede estar vacío")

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
        """Valida que el precio sea convertible a float y mayor que cero."""
        # HECHO TODO E04: implementar `Curso.precio_base`

        if not Curso._es_convertible(valor, float) or not float(valor) > 0:
            raise ValueError("Precio inválido")
        self._precio_base = float(valor)

    @property
    def tipo(self) -> str:
        """Prefijo del subtipo (propiedad calculada).

        Se obtiene directamente de PREFIJO para evitar almacenar
        información redundante en cada instancia.
        """
        return self.PREFIJO

    def recargo(self) -> float:
        """Recargo por capacidades; la base no tiene ninguno."""
        return 0.0

    def factor(self) -> float:
        """Factor multiplicativo propio del subtipo.

        Depende del atributo distintivo del subtipo y de ``ESCALA``.

        Se generalizó el cálculo en Curso porque todos los subtipos
        utilizan la misma fórmula, únicamente cambia el atributo
        distintivo y el valor de la escala.
        """
        # HECHO TODO E05: implementar `Presencial.factor`
        # HECHO TODO E05: implementar `EnLinea.factor`
        # HECHO TODO E05: implementar `Intensivo.factor`
        # MEJORA: generalización del cálculo del factor en Curso.
        return 1 + self.redondear(self.valor_atributo() / self.ESCALA)

    @abstractmethod
    def valor_atributo(self) -> int:
        """Valor del atributo distintivo del subtipo (para persistencia).

        Permite obtener dicho atributo de manera polimórfica sin
        necesidad de conocer el subtipo del curso.
        """

    def _calcular(self, dias: int) -> float:
        """Tarifa del subtipo por ``dias`` (fórmula: §6 del DOCX, por deducir).

        Calcula el importe considerando el precio base, los días,
        el factor del subtipo y el recargo de sus capacidades.
        """
        # HECHO TODO E04: implementar `Curso._calcular`
        return Tarifable.redondear(self.precio_base * dias * self.factor() * (1 + self.recargo()))

    def copiar(self) -> "Curso":
        """Crea un objeto equivalente con clave NUEVA (identidad distinta).

        Reutiliza el método crear para obtener un curso del mismo
        subtipo y con los mismos atributos, sin conservar su clave.
        """
        # HECHO TODO E05: implementar `Curso.copiar`
        return self.crear(self.tipo, self.nombre, self.precio_base, self.valor_atributo())

    @staticmethod
    def crear(prefijo: str, nombre: str, precio_base: float, valor: int, clave: str | None = None) -> "Curso":
        """Fábrica polimórfica: reconstruye el subtipo correcto según el prefijo.

        Centraliza la creación de cursos y permite reconstruirlos
        a partir de los datos recuperados de la persistencia.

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
        """Representación textual del curso con su clave, nombre y precio por día."""
        return f"{self.clave} {self.nombre} (${self.precio_base:.2f}/día)"

    @staticmethod
    def _es_convertible(valor: str | int | float, tipo: type[int] | type[float]) -> bool:
        """Comprueba si un valor puede convertirse al tipo numérico indicado.

        Centraliza la comprobación para reutilizarla en las validaciones
        de los atributos y evitar repetir el manejo de excepciones.
        """
        try:
            tipo(valor)
            return True
        except (ValueError, TypeError, OverflowError):
            return False


class Capacidad:
    """Raíz de las capacidades: termina la cadena cooperativa de ``super()``.

    Proporciona valores neutros que permiten acumular los recargos
    y las etiquetas de las capacidades mediante herencia múltiple.
    """

    def recargo(self) -> float:
        """Recargo neutro."""
        return 0.0

    def etiquetas(self) -> list[str]:
        """Etiquetas acumuladas por la cadena de ``super()``."""
        return []


class Certificable(Capacidad):
    """Capacidad: incluye examen de certificación."""

    # Recargo del 15 % por incluir la certificación.
    RECARGO: ClassVar[float] = 0.15
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        """Suma el recargo de certificación al de las demás capacidades."""
        # HECHO TODO E05: implementar `Certificable.recargo`
        return Certificable.RECARGO + super().recargo()

    def etiquetas(self) -> list[str]:
        """Agrega la etiqueta certificable a las etiquetas acumuladas."""
        # HECHO TODO E05: implementar `Certificable.etiquetas`
        return ["certificable"] + super().etiquetas()


class ConMaterial(Capacidad):
    """Capacidad: incluye libro y plataforma."""

    # Recargo del 7 % por incluir material didáctico.
    RECARGO: ClassVar[float] = 0.07
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def recargo(self) -> float:
        """Suma el recargo del material al de las demás capacidades."""
        # HECHO TODO E05: implementar `ConMaterial.recargo`
        return ConMaterial.RECARGO + super().recargo()

    def etiquetas(self) -> list[str]:
        """Agrega la etiqueta con_material a las etiquetas acumuladas."""
        # HECHO TODO E05: implementar `ConMaterial.etiquetas`
        return ["con_material"] + super().etiquetas()


class Presencial(Certificable, Curso):
    """Curso en aula. Atributo ``horas_semana`` (horas por semana) entre 2 y 20.

    Hereda la capacidad Certificable para incluir el recargo
    correspondiente al examen de certificación.
    """

    # HECHO TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    # Prefijo que identifica a los cursos presenciales.
    PREFIJO: ClassVar[str] = "PRE"

    # Escala utilizada para calcular el factor a partir de las horas semanales.
    ESCALA: ClassVar[int] = 20
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, horas_semana: int, clave: str | None = None) -> None:
        """Inicializa los atributos comunes del curso y sus horas semanales."""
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
        """Valida que las horas semanales correspondan a un entero entre 2 y 20."""
        # HECHO TODO E05: implementar `Presencial.horas_semana`
        if Curso._es_convertible(valor, int) and float(valor) == int(valor) and 2 <= int(valor) <= 20:
            self._horas_semana = int(valor)
        else:
            raise ValueError("Las horas deben ser un número entero entre 2 y 20.")

    # HECHO TODO E05: implementar `Presencial.factor`
    # Factor propio del subtipo; depende de `horas_semana` y de `ESCALA`.
    # MEJORA: implementación generalizada en Curso.factor().

    def valor_atributo(self) -> int:
        """Devuelve las horas semanales como atributo distintivo del curso."""
        # HECHO TODO E05: implementar `Presencial.valor_atributo`
        return self.horas_semana


class EnLinea(ConMaterial, Curso):
    """Curso en línea. Atributo ``sesiones`` (sesiones) entre 4 y 48.

    Hereda la capacidad ConMaterial para incluir el recargo
    correspondiente al material didáctico.
    """

    # HECHO TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    # Prefijo que identifica a los cursos en línea.
    PREFIJO: ClassVar[str] = "LIN"

    # Escala utilizada para calcular el factor a partir de las sesiones.
    ESCALA: ClassVar[int] = 48
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, sesiones: int, clave: str | None = None) -> None:
        """Inicializa los atributos comunes del curso y su número de sesiones."""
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
        """Valida que el número de sesiones corresponda a un entero entre 4 y 48."""
        # HECHO TODO E05: implementar `EnLinea.sesiones`
        if Curso._es_convertible(valor, int) and float(valor) == int(valor) and 4 <= int(valor) <= 48:
            self._sesiones = int(valor)
        else:
            raise ValueError("Las sesiones deben ser un número entero entre 4 y 48.")

    # HECHO TODO E05: implementar `EnLinea.factor`
    # Factor propio del subtipo; depende de `sesiones` y de `ESCALA`.
    # MEJORA: implementación generalizada en Curso.factor().

    def valor_atributo(self) -> int:
        """Devuelve el número de sesiones como atributo distintivo del curso."""
        # HECHO TODO E05: implementar `EnLinea.valor_atributo`
        return self.sesiones


class Intensivo(Certificable, ConMaterial, Curso):
    """Curso intensivo. Atributo ``nivel_mcer`` (nivel MCER 1–6) entre 1 y 6.

    Hereda ambas capacidades para incluir la certificación
    y el material didáctico en un mismo curso.
    """


    # HECHO TODO E05: declarar las capacidades que hereda y su orden (§6 y prueba 05)

    # Prefijo que identifica a los cursos intensivos.
    PREFIJO: ClassVar[str] = "INT"

    # Escala utilizada para calcular el factor a partir del nivel MCER.
    ESCALA: ClassVar[int] = 6
    # HECHO TODO E05: valor por deducir de los ejemplos (§6)

    def __init__(self, nombre: str, precio_base: float, nivel_mcer: int, clave: str | None = None) -> None:
        """Inicializa los atributos comunes del curso y su nivel MCER."""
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
        """Valida que el nivel MCER corresponda a un entero entre 1 y 6."""
        # HECHO TODO E05: implementar `Intensivo.nivel_mcer`
        if Curso._es_convertible(valor, int) and float(valor) == int(valor) and 1 <= int(valor) <= 6:
            self._nivel_mcer = int(valor)
        else:
            raise ValueError("El nivel debe ser un número entero entre 1 y 6.")

    # HECHO TODO E05: implementar `Intensivo.factor`
    # Factor propio del subtipo; depende de `nivel_mcer` y de `ESCALA`.
    # MEJORA: implementación generalizada en Curso.factor().

    def valor_atributo(self) -> int:
        """Devuelve el nivel MCER como atributo distintivo del curso."""
        # HECHO TODO E05: implementar `Intensivo.valor_atributo`
        return self.nivel_mcer

    def recargo(self) -> float:
        """Colisión: ambas capacidades definen recargo(); resuélvela de forma explícita (regla: §6).

        Se redefine el método para sumar explícitamente ambos recargos,
        obteniendo un recargo total del 22 % sin depender del orden
        de resolución de métodos (MRO).
        """
        # HECHO TODO E05: implementar `Intensivo.recargo`
        return ConMaterial.RECARGO + Certificable.RECARGO
