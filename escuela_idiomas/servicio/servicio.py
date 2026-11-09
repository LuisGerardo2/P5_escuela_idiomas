"""E15–E16 y E12. Fachada única del dominio Escuela de idiomas.

Referencias: p23_contexto3.py (``__enter__``/``__exit__``), jerarquia13.py
(clase anidada ``Monitor``), thread07.py (hilo como clase), construccion09.py.
"""

import threading
from collections.abc import Callable
from datetime import date
from pathlib import Path
from types import TracebackType
from typing import ClassVar

from ..concurrencia.tarea import TareaPeriodica
from ..eventos.oyentes import Oyente
from ..modelo.actor import Alumno
from ..modelo.catalogo import OfertaAcademica
from ..modelo.elemento import Curso
from ..modelo.transaccion import Inscripcion
from ..persistencia import respaldo
from ..persistencia.conexion import abrir
from ..persistencia.repositorios import (
    RepositorioAlumno,
    RepositorioCurso,
    RepositorioInscripcion,
)


class ServicioIdiomas:
    """Fachada: casos de uso, eventos, monitor y reportes."""

    PLAZO: ClassVar[int] = 7
    """Días máximos que una inscripcion puede permanecer EN_CURSO."""

    class Monitor(TareaPeriodica):
        """Hilo vigilante: clase anidada con referencia explícita a su servicio."""

        def __init__(self, servicio: "ServicioIdiomas", periodo: float) -> None:
            # TODO E12: implementar `ServicioIdiomas.Monitor.__init__`
            raise NotImplementedError

        def ejecutar(self) -> None:
            # TODO E12: implementar `ServicioIdiomas.Monitor.ejecutar`
            raise NotImplementedError

    def __init__(
        self,
        ruta_bd: str = ":memory:",
        reloj: Callable[[], date] = date.today,
    ) -> None:
        """``reloj`` inyectable para pruebas deterministas."""
        self._ruta_bd = ruta_bd
        self._reloj = reloj
        self._oyentes: list[Oyente] = []
        self._candado = threading.Lock()
        self._monitor: ServicioIdiomas.Monitor | None = None
        self.catalogo = OfertaAcademica()

    # ---------------------------------------------------------------- ciclo de vida
    def __enter__(self) -> "ServicioIdiomas":
        # TODO E15: implementar `ServicioIdiomas.__enter__`
        raise NotImplementedError

    def __exit__(
        self,
        tipo: type[BaseException] | None,
        valor: BaseException | None,
        traza: TracebackType | None,
    ) -> None:
        # TODO E15: implementar `ServicioIdiomas.__exit__`
        raise NotImplementedError

    # ---------------------------------------------------------------- eventos
    def suscribir(self, oyente: Oyente) -> None:
        # TODO E15: implementar `ServicioIdiomas.suscribir`
        raise NotImplementedError

    def _emitir(self, evento: str, detalle: str) -> None:
        # TODO E15: implementar `ServicioIdiomas._emitir`
        raise NotImplementedError

    # ---------------------------------------------------------------- casos de uso
    def registrar_curso(self, curso: Curso) -> None:
        # TODO E15: implementar `ServicioIdiomas.registrar_curso`
        raise NotImplementedError

    def registrar_alumno(self, alumno: Alumno) -> None:
        # TODO E15: implementar `ServicioIdiomas.registrar_alumno`
        raise NotImplementedError

    def alumnos(self) -> list[Alumno]:
        # TODO E15: implementar `ServicioIdiomas.alumnos`
        raise NotImplementedError

    def abrir(self, clave_alumno: str) -> Inscripcion:
        """Abre una inscripcion con la fecha del reloj inyectado."""
        # TODO E15: implementar `ServicioIdiomas.abrir`
        raise NotImplementedError

    def agregar_linea(self, clave_inscripcion: str, clave_curso: str, dias: int) -> Inscripcion:
        # TODO E15: implementar `ServicioIdiomas.agregar_linea`
        raise NotImplementedError

    def cambiar_estado(self, clave_inscripcion: str, nuevo: str) -> Inscripcion:
        # TODO E15: implementar `ServicioIdiomas.cambiar_estado`
        raise NotImplementedError

    def inscripciones(self, estado: str | None = None) -> list[Inscripcion]:
        """Todas o sólo las del estado indicado."""
        # TODO E15: implementar `ServicioIdiomas.inscripciones`
        raise NotImplementedError

    def _requerir(self, clave: str) -> Inscripcion:
        # TODO E15: implementar `ServicioIdiomas._requerir`
        raise NotImplementedError

    # ---------------------------------------------------------------- monitor
    def revisar(self) -> tuple[int, int]:
        """Reglas del monitor; devuelve (canceladas, alertas emitidas).

        1. ABIERTA sin líneas con antigüedad >= 1 día → CANCELADA.
        2. EN_CURSO con antigüedad > PLAZO y sin alerta previa → alerta ÚNICA
           (el indicador ``alertada`` se persiste).
        """
        # TODO E12: implementar `ServicioIdiomas.revisar`
        raise NotImplementedError

    def iniciar_monitor(self, periodo: float = 60.0) -> None:
        # TODO E12: implementar `ServicioIdiomas.iniciar_monitor`
        raise NotImplementedError

    def detener_monitor(self) -> None:
        # TODO E12: implementar `ServicioIdiomas.detener_monitor`
        raise NotImplementedError

    @property
    def monitor(self) -> "ServicioIdiomas.Monitor | None":
        return self._monitor

    # ---------------------------------------------------------------- respaldo
    def respaldar(self, ruta: str | Path) -> int:
        # TODO E14: implementar `ServicioIdiomas.respaldar`
        raise NotImplementedError

    # ---------------------------------------------------------------- reportes
    def conteo_por_estado(self) -> dict[str, int]:
        """Número de inscripciones por estado (los 4 estados siempre presentes)."""
        # TODO E16: implementar `ServicioIdiomas.conteo_por_estado`
        raise NotImplementedError

    def ingresos_por_tipo(self) -> dict[str, float]:
        """Suma de importes de inscripciones CERRADAS agrupada por tipo de curso."""
        # TODO E16: implementar `ServicioIdiomas.ingresos_por_tipo`
        raise NotImplementedError

    def top_cursos(self, n: int = 3) -> list[tuple[str, int]]:
        """Los ``n`` cursos más usados (clave, días acumulados), descendente."""
        # TODO E16: implementar `ServicioIdiomas.top_cursos`
        raise NotImplementedError

    def ticket_promedio(self) -> float:
        """Promedio del total de las inscripciones CERRADAS (0.0 si no hay)."""
        # TODO E16: implementar `ServicioIdiomas.ticket_promedio`
        raise NotImplementedError
