"""E07–E08 y E14. Transacción con estados, composición de líneas y totales.

Referencias: demo.py y jerarquia13.py (clase anidada), construccion13.py
(la parte la crea el todo), thread07.py (sección crítica), persistencia03.py
(pickle de objetos).
"""

import threading
from datetime import date
from typing import ClassVar

from .actor import Alumno
from .clave import Clave
from .contrato import Tarifable
from .elemento import Curso


class Inscripcion:
    """Transacción del dominio: inscripción a cursos."""

    PREFIJO: ClassVar[str] = "INS"
    ABIERTA: ClassVar[str] = "ABIERTA"
    EN_CURSO: ClassVar[str] = "EN_CURSO"
    CERRADA: ClassVar[str] = "CERRADA"
    CANCELADA: ClassVar[str] = "CANCELADA"
    #HECHO TODO E07: traducir el diagrama de estados (§6) a una tabla de transiciones
    TRANSICIONES: ClassVar[dict[str, tuple[str, ...]]] = {
        ABIERTA: (EN_CURSO, CANCELADA), EN_CURSO: (CERRADA, CANCELADA),
        CERRADA: (), CANCELADA: (),
    }

    class Linea:
        """Parte de la composición: sólo existe dentro de su transacción."""

        def __init__(self, contenedora: "Inscripcion", curso: Curso, dias: int) -> None:
            # TODO E07: implementar `Inscripcion.Linea.__init__`
            raise NotImplementedError

        @property
        def contenedora(self) -> "Inscripcion":
            """Referencia explícita al todo."""
            # TODO E07: implementar `Inscripcion.Linea.contenedora`
            raise NotImplementedError

        @property
        def curso(self) -> Curso:
            # TODO E07: implementar `Inscripcion.Linea.curso`
            raise NotImplementedError

        @property
        def dias(self) -> int:
            # TODO E07: implementar `Inscripcion.Linea.dias`
            raise NotImplementedError

        def importe(self) -> float:
            """Importe de la línea = cotización polimórfica del curso."""
            # TODO E08: implementar `Inscripcion.Linea.importe`
            raise NotImplementedError

    def __init__(
        self,
        alumno: Alumno,
        fecha: date,
        clave: str | None = None,
        estado: str = "ABIERTA",
        alertada: bool = False,
    ) -> None:
        # TODO E07: implementar `Inscripcion.__init__`
        raise NotImplementedError

    @property
    def clave(self) -> str:
        # TODO E07: implementar `Inscripcion.clave`
        raise NotImplementedError

    @property
    def alumno(self) -> Alumno:
        # TODO E07: implementar `Inscripcion.alumno`
        raise NotImplementedError

    @property
    def fecha(self) -> date:
        # TODO E07: implementar `Inscripcion.fecha`
        raise NotImplementedError

    @property
    def estado(self) -> str:
        # TODO E07: implementar `Inscripcion.estado`
        raise NotImplementedError

    @property
    def lineas(self) -> tuple["Inscripcion.Linea", ...]:
        """Vista inmutable de las líneas."""
        # TODO E07: implementar `Inscripcion.lineas`
        raise NotImplementedError

    def agregar(self, curso: Curso, dias: int) -> "Inscripcion.Linea":
        """Crea y posee una línea; sólo en estado ABIERTA. Sección crítica."""
        # TODO E07: implementar `Inscripcion.agregar`
        raise NotImplementedError

    def _restaurar_linea(self, curso: Curso, dias: int) -> None:
        """Uso exclusivo de persistencia: agrega sin validar el estado."""
        # TODO E07: implementar `Inscripcion._restaurar_linea`
        raise NotImplementedError

    def cambiar_estado(self, nuevo: str) -> None:
        """Aplica una transición válida de TRANSICIONES.

        Raises:
            ValueError: transición no permitida o EN_CURSO sin líneas.
        """
        # TODO E07: implementar `Inscripcion.cambiar_estado`
        raise NotImplementedError

    def antiguedad(self, hoy: date) -> int:
        """Días transcurridos desde la apertura."""
        # TODO E07: implementar `Inscripcion.antiguedad`
        raise NotImplementedError

    def subtotal(self) -> float:
        """Suma de importes de las líneas."""
        # TODO E08: implementar `Inscripcion.subtotal`
        raise NotImplementedError

    def descuento(self) -> float:
        """Monto de descuento según el nivel del alumno."""
        # TODO E08: implementar `Inscripcion.descuento`
        raise NotImplementedError

    def total(self) -> float:
        """Total = subtotal - descuento."""
        # TODO E08: implementar `Inscripcion.total`
        raise NotImplementedError

    def __getstate__(self) -> dict[str, object]:
        """Excluye el candado (no serializable), equivalente a ``transient``."""
        # TODO E14: implementar `Inscripcion.__getstate__`
        raise NotImplementedError

    def __setstate__(self, estado: dict[str, object]) -> None:
        """Restaura atributos y crea un candado nuevo."""
        # TODO E14: implementar `Inscripcion.__setstate__`
        raise NotImplementedError

    def __str__(self) -> str:
        # TODO E07: implementar `Inscripcion.__str__`
        raise NotImplementedError
