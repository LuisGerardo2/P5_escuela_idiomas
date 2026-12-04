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
from ..persistencia import respaldo, repositorios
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
            #HECHO TODO E12: implementar `ServicioIdiomas.Monitor.__init__`
            super().__init__(periodo,"Monitor")
            self.servicio=servicio
            self._periodo=periodo


        def ejecutar(self) -> None:
            #HECHO TODO E12: implementar `ServicioIdiomas.Monitor.ejecutar`
            self.servicio.revisar()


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
        # HECHO TODO E15: implementar `ServicioIdiomas.__enter__`
        self._con = abrir(self._ruta_bd)

        self._repo_cursos = RepositorioCurso(self._con)
        self._repo_alumnos = RepositorioAlumno(self._con)

        self._repo_inscripciones = RepositorioInscripcion(
            self._con,
            self._repo_cursos,
            self._repo_alumnos
        )

        for curso in self._repo_cursos.todos():
            self.catalogo.agregar(curso)

        return self

    def __exit__(
        self,
        tipo: type[BaseException] | None,
        valor: BaseException | None,
        traza: TracebackType | None,
    ) -> None:
        #HECHO TODO E15: implementar `ServicioIdiomas.__exit__`
        try:
            self.detener_monitor()
        finally:
            self._con.close()

    # ---------------------------------------------------------------- eventos
    def suscribir(self, oyente: Oyente) -> None:
        #HEHCO TODO E15: implementar `ServicioIdiomas.suscribir`
        with self._candado:
            self._oyentes.append(oyente)

    def _emitir(self, evento: str, detalle: str) -> None:
        # TODO E15: implementar `ServicioIdiomas._emitir`
        for oyente in self._oyentes:
            oyente.notificar(evento, detalle)

    # ---------------------------------------------------------------- casos de uso
    def registrar_curso(self, curso: Curso) -> None:
        # TODO E15: implementar `ServicioIdiomas.registrar_curso`
        with self._candado:
            if any(c.clave == curso.clave for c in self.catalogo.todos()):
                raise ValueError("Clave repetida")

            self._repo_cursos.guardar(curso)
            self.catalogo.agregar(curso)

        self._emitir("ALTA", curso.clave)

    def registrar_alumno(self, alumno: Alumno) -> None:
        #HECHO TODO E15: implementar `ServicioIdiomas.registrar_alumno`
        with self._candado:
            if self._repo_alumnos.obtener(alumno.clave) is not None:
                raise ValueError("Clave repetida")

            self._repo_alumnos.guardar(alumno)

        self._emitir("ALTA", alumno.clave)

    def alumnos(self) -> list[Alumno]:
        #HECHO TODO E15: implementar `ServicioIdiomas.alumnos`
        return self._repo_alumnos.todos()

    def abrir(self, clave_alumno: str) -> Inscripcion:
        """Abre una inscripcion con la fecha del reloj inyectado."""
        #HECHO TODO E15: implementar `ServicioIdiomas.abrir`
        alumno = self._repo_alumnos.obtener(clave_alumno)

        if alumno is None:
            raise ValueError("Alumno inexistente")

        inscripcion = Inscripcion(alumno, self._reloj())

        self._repo_inscripciones.guardar(inscripcion)

        self._emitir("ALTA", inscripcion.clave)

        return inscripcion

    def agregar_linea(self, clave_inscripcion: str, clave_curso: str, dias: int) -> Inscripcion:
        #HECHO TODO E15: implementar `ServicioIdiomas.agregar_linea`
        with self._candado:
            inscripcion = self._requerir(clave_inscripcion)

            curso = self._repo_cursos.obtener(clave_curso)

            if curso is None:
                raise ValueError("Curso inexistente")

            inscripcion.agregar(curso, dias)

            self._repo_inscripciones.guardar(inscripcion)

            return inscripcion

    def cambiar_estado(self, clave_inscripcion: str, nuevo: str) -> Inscripcion:
        # TODO E15: implementar `ServicioIdiomas.cambiar_estado`
        with self._candado:
            inscripcion = self._requerir(clave_inscripcion)

            inscripcion.cambiar_estado(nuevo)

            self._repo_inscripciones.guardar(inscripcion)

        self._emitir("ESTADO", inscripcion.clave)

        return inscripcion

    def inscripciones(self, estado: str | None = None) -> list[Inscripcion]:
        """Todas o sólo las del estado indicado."""
        # TODO E15: implementar `ServicioIdiomas.inscripciones`
        with self._candado:
            inscripciones = self._repo_inscripciones.todos()

            if estado is None:
                return inscripciones

            return [i for i in inscripciones if i.estado == estado]

    def _requerir(self, clave: str) -> Inscripcion:
        # TODO E15: implementar `ServicioIdiomas._requerir`
        inscripcion = self._repo_inscripciones.obtener(clave)

        if inscripcion is None:
            raise ValueError("Inscripción inexistente")

        return inscripcion

    # ---------------------------------------------------------------- monitor
    def revisar(self) -> tuple[int, int]:
        """Reglas del monitor; devuelve (canceladas, alertas emitidas).
        1. ABIERTA sin líneas con antigüedad >= 1 día → CANCELADA.
        2. EN_CURSO con antigüedad > PLAZO y sin alerta previa → alerta ÚNICA
           (el indicador ``alertada`` se persiste).
        """
        #HECHO TODO E12: implementar `ServicioIdiomas.revisar`
        canceladas = alertas = 0
        with self._candado:
            for t in self._repo_inscripciones.todos():
                edad = t.antiguedad(self._reloj())
                if t.estado == t.ABIERTA and not t.lineas and edad >= 1:
                    t.cambiar_estado(t.CANCELADA)
                    self._repo_inscripciones.guardar(t)
                    self._emitir("CANCELACION", t.clave)
                    canceladas += 1
                elif t.estado == t.EN_CURSO and edad > self.PLAZO and not t.alertada:
                    t.alertada = True
                    self._repo_inscripciones.guardar(t)
                    self._emitir("ALERTA", t.clave)
                    alertas += 1
        return canceladas, alertas

    def iniciar_monitor(self, periodo: float = 60.0) -> None:
        # HECHO TODO E12: implementar `ServicioIdiomas.iniciar_monitor`
        if self._monitor is None or not self._monitor.is_alive():
            self._monitor = self.Monitor(self, periodo)
            self._monitor.start()

    def detener_monitor(self) -> None:
        #HECHO TODO E12: implementar `ServicioIdiomas.detener_monitor`
        if self._monitor is not None:
            self._monitor.detener()
            if self._monitor.is_alive():
                self._monitor.join()

    @property
    def monitor(self) -> "ServicioIdiomas.Monitor | None":
        return self._monitor

    # ---------------------------------------------------------------- respaldo
    def respaldar(self, ruta: str | Path) -> int:
        #HECHO TODO E14: implementar `ServicioIdiomas.respaldar`
        with self._candado:
            return respaldo.respaldar(ruta, list(self._repo_inscripciones.todos()))



    # ---------------------------------------------------------------- reportes
    def conteo_por_estado(self) -> dict[str, int]:
        """Número de inscripciones por estado (los 4 estados siempre presentes)."""
        #HECHO TODO E16: implementar `ServicioIdiomas.conteo_por_estado`
        conteo = dict.fromkeys(Inscripcion.TRANSICIONES, 0)

        for inscripcion in self.inscripciones():
            conteo[inscripcion.estado] += 1

        return conteo

    def ingresos_por_tipo(self) -> dict[str, float]:
        """Suma de importes de inscripciones CERRADAS agrupada por tipo de curso."""
        #HECHO TODO E16: implementar `ServicioIdiomas.ingresos_por_tipo`
        ingresos: dict[str, float] = {}

        for inscripcion in self.inscripciones(Inscripcion.CERRADA):
            for linea in inscripcion.lineas:
                tipo = linea.curso.tipo

                importe = linea.importe() * (
                        1 - inscripcion.alumno.descuento()
                )

                ingresos[tipo] = ingresos.get(tipo, 0.0) + importe

        return {
            tipo: round(valor, 2)
            for tipo, valor in ingresos.items()
        }

    def top_cursos(self, n: int = 3) -> list[tuple[str, int]]:
        """Los ``n`` cursos más usados (clave, días acumulados), descendente."""
        #HECHO TODO E16: implementar `ServicioIdiomas.top_cursos`
        conteo: dict[str, int] = {}

        for inscripcion in self.inscripciones():
            for linea in inscripcion.lineas:
                clave = linea.curso.clave
                conteo[clave] = conteo.get(clave, 0) + linea.dias

        return sorted(
            conteo.items(),
            key=lambda t: t[1],
            reverse=True
        )[:n]

    def ticket_promedio(self) -> float:
        """Promedio del total de las inscripciones CERRADAS (0.0 si no hay)."""
        #HECHO TODO E16: implementar `ServicioIdiomas.ticket_promedio`
        inscripciones = self.inscripciones(Inscripcion.CERRADA)

        if not inscripciones:
            return 0.0

        return sum(i.total() for i in inscripciones) / len(inscripciones)
