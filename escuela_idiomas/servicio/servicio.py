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
    """Fachada: casos de uso, eventos, monitor y reportes.

    Centraliza las operaciones del sistema y coordina la comunicación
    entre el modelo del dominio, la persistencia y los oyentes.
    """

    PLAZO: ClassVar[int] = 7
    """Días que una inscripción puede permanecer EN_CURSO antes de generar una alerta."""

    class Monitor(TareaPeriodica):
        """Hilo vigilante: clase anidada con referencia explícita a su servicio.

        Delega en el servicio la revisión periódica de las inscripciones.
        """

        def __init__(self, servicio: "ServicioIdiomas", periodo: float) -> None:
            """Inicializa la tarea periódica y almacena la referencia
            al servicio sobre el cual realizará las revisiones.
            """
            # HECHO TODO E12: implementar `ServicioIdiomas.Monitor.__init__`
            super().__init__(periodo, "Monitor")
            self.servicio = servicio

        def ejecutar(self) -> None:
            """Ejecuta las reglas de revisión del servicio en cada ciclo."""
            # HECHO TODO E12: implementar `ServicioIdiomas.Monitor.ejecutar`
            self.servicio.revisar()

    def __init__(
        self,
        ruta_bd: str = ":memory:",
        reloj: Callable[[], date] = date.today,
    ) -> None:
        """``reloj`` inyectable para pruebas deterministas.

        Inicializa los recursos del servicio y permite proporcionar
        una función que determine la fecha actual, facilitando
        las pruebas de antigüedad de las inscripciones.
        """
        self._ruta_bd = ruta_bd
        self._reloj = reloj

        # Colección de oyentes suscritos a los eventos del servicio.
        self._oyentes: list[Oyente] = []

        # Protege el acceso a los recursos compartidos entre hilos.
        self._candado = threading.Lock()

        # Referencia al monitor, que se crea cuando se solicita su inicio.
        self._monitor: ServicioIdiomas.Monitor | None = None

        # Catálogo de cursos disponibles en memoria.
        self.catalogo = OfertaAcademica()

    # ---------------------------------------------------------------- ciclo de vida
    def __enter__(self) -> "ServicioIdiomas":
        """Inicializa los recursos al ingresar al bloque with.

        Abre la conexión, crea los repositorios y recupera los cursos
        almacenados para reconstruir el catálogo en memoria.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas.__enter__`
        self._con = abrir(self._ruta_bd)

        self._repo_cursos = RepositorioCurso(self._con)
        self._repo_alumnos = RepositorioAlumno(self._con)

        self._repo_inscripciones = RepositorioInscripcion(self._con, self._repo_cursos, self._repo_alumnos)

        # Recupera los cursos persistidos para incorporarlos al catálogo.
        for curso in self._repo_cursos.todos():
            self.catalogo.agregar(curso)

        return self

    def __exit__(
        self,
        tipo: type[BaseException] | None,
        valor: BaseException | None,
        traza: TracebackType | None,
    ) -> None:
        """Libera los recursos al finalizar el bloque with.

        Detiene el monitor antes de cerrar la conexión para evitar
        que el hilo continúe realizando consultas sobre ella.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas.__exit__`
        try:
            self.detener_monitor()
        finally:
            # Garantiza el cierre de la conexión incluso ante una excepción.
            self._con.close()

    # ---------------------------------------------------------------- eventos
    def suscribir(self, oyente: Oyente) -> None:
        """Registra un oyente para recibir los eventos del servicio."""
        # HECHO TODO E15: implementar `ServicioIdiomas.suscribir`
        with self._candado:
            self._oyentes.append(oyente)

    def _emitir(self, evento: str, detalle: str) -> None:
        """Notifica un evento y su detalle a todos los oyentes suscritos.

        Utiliza el contrato Oyente para aplicar el patrón Observer
        sin depender de una implementación concreta.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas._emitir`

        # Obtiene una copia de los oyentes para evitar modificaciones
        # concurrentes durante el recorrido.
        with self._candado:
            oyentes = self._oyentes.copy()

        # Notifica fuera de la sección crítica para evitar bloqueos
        # si un oyente realiza otra operación sobre el servicio.
        for oyente in oyentes:
            oyente.notificar(evento, detalle)

    # ---------------------------------------------------------------- casos de uso
    def registrar_curso(self, curso: Curso) -> None:
        """Registra un curso en la base de datos y en el catálogo.

        Comprueba que su clave no esté repetida y notifica el alta
        una vez completada la operación.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas.registrar_curso`
        with self._candado:
            if any(c.clave == curso.clave for c in self.catalogo.todos()):
                raise ValueError("Clave repetida")

            self._repo_cursos.guardar(curso)
            self.catalogo.agregar(curso)

        self._emitir("ALTA", curso.clave)

    def registrar_alumno(self, alumno: Alumno) -> None:
        """Registra un alumno verificando que su clave no exista
        previamente y notifica el alta a los oyentes.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas.registrar_alumno`
        with self._candado:
            if self._repo_alumnos.obtener(alumno.clave) is not None:
                raise ValueError("Clave repetida")

            self._repo_alumnos.guardar(alumno)

        self._emitir("ALTA", alumno.clave)

    def alumnos(self) -> list[Alumno]:
        """Recupera todos los alumnos registrados mediante su repositorio."""
        # HECHO TODO E15: implementar `ServicioIdiomas.alumnos`
        with self._candado:
            return self._repo_alumnos.todos()

    def abrir(self, clave_alumno: str, fecha: date | None = None) -> Inscripcion:
        """Abre una inscripcion con la fecha del reloj inyectado.

        Permite proporcionar una fecha específica o utilizar la fecha
        del reloj cuando no se indica ninguna. Verifica la existencia
        del alumno, guarda la inscripción y notifica su alta.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas.abrir`
        with self._candado:
            alumno = self._repo_alumnos.obtener(clave_alumno)

            if alumno is None:
                raise ValueError("Alumno inexistente")

            inscripcion = Inscripcion(alumno, fecha if fecha is not None else self._reloj())

            self._repo_inscripciones.guardar(inscripcion)

        self._emitir("ALTA", inscripcion.clave)

        return inscripcion

    def agregar_linea(self, clave_inscripcion: str, clave_curso: str, dias: int) -> Inscripcion:
        """Agrega un curso a una inscripción existente.

        Recupera los objetos mediante sus repositorios y delega
        en Inscripcion las validaciones correspondientes a sus líneas.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas.agregar_linea`
        with self._candado:
            inscripcion = self._requerir(clave_inscripcion)

            curso = self._repo_cursos.obtener(clave_curso)

            if curso is None:
                raise ValueError("Curso inexistente")

            inscripcion.agregar(curso, dias)

            self._repo_inscripciones.guardar(inscripcion)

            return inscripcion

    def cambiar_estado(self, clave_inscripcion: str, nuevo: str) -> Inscripcion:
        """Modifica el estado de una inscripción.

        Delega la validación de las transiciones al modelo del dominio,
        persiste los cambios y notifica el cambio de estado.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas.cambiar_estado`
        with self._candado:
            inscripcion = self._requerir(clave_inscripcion)

            inscripcion.cambiar_estado(nuevo)

            self._repo_inscripciones.guardar(inscripcion)

        self._emitir("ESTADO", inscripcion.clave)

        return inscripcion

    def inscripciones(self, estado: str | None = None) -> list[Inscripcion]:
        """Todas o sólo las del estado indicado.

        Recupera las inscripciones y permite aplicar un filtro opcional
        por estado sin modificar los registros almacenados.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas.inscripciones`
        with self._candado:
            inscripciones = self._repo_inscripciones.todos()

            if estado is None:
                return inscripciones

            return [i for i in inscripciones if i.estado == estado]

    def _requerir(self, clave: str) -> Inscripcion:
        """Recupera una inscripción cuya existencia es necesaria
        para realizar una operación.

        Debe invocarse desde una sección protegida por el candado.

        Raises:
            ValueError: si la inscripción no existe.
        """
        # HECHO TODO E15: implementar `ServicioIdiomas._requerir`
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

        Protege la revisión mediante un candado y emite los eventos
        después de liberar los recursos compartidos.
        """
        # HECHO TODO E12: implementar `ServicioIdiomas.revisar`
        canceladas = alertas = 0

        # Almacena temporalmente los eventos generados durante la revisión.
        eventos: list[tuple[str, str]] = []

        with self._candado:
            for t in self._repo_inscripciones.todos():
                # Calcula la antigüedad utilizando el reloj inyectado.
                edad = t.antiguedad(self._reloj())

                # Cancela las inscripciones abiertas sin líneas
                # que tengan al menos un día de antigüedad.
                if t.estado == t.ABIERTA and not t.lineas and edad >= 1:
                    t.cambiar_estado(t.CANCELADA)
                    self._repo_inscripciones.guardar(t)
                    eventos.append(("CANCELACION", t.clave))
                    canceladas += 1

                # Emite una alerta cuando se supera el plazo establecido.
                elif t.estado == t.EN_CURSO and edad > self.PLAZO and not t.alertada:
                    # Persiste el indicador para evitar alertas repetidas,
                    # incluso después de reiniciar el sistema.
                    t.alertada = True
                    self._repo_inscripciones.guardar(t)
                    eventos.append(("ALERTA", t.clave))
                    alertas += 1

        # Notifica los eventos fuera de la sección crítica para evitar
        # que los oyentes provoquen un bloqueo del servicio.
        for evento, detalle in eventos:
            self._emitir(evento, detalle)

        return canceladas, alertas

    def iniciar_monitor(self, periodo: float = 60.0) -> None:
        """Inicia el monitor con el periodo de revisión indicado en segundos.

        Crea un nuevo hilo únicamente si no existe un monitor
        o si el anterior ha finalizado.
        """
        # HECHO TODO E12: implementar `ServicioIdiomas.iniciar_monitor`
        if self._monitor is None or not self._monitor.is_alive():
            self._monitor = self.Monitor(self, periodo)
            self._monitor.start()

    def detener_monitor(self) -> None:
        """Solicita la detención cooperativa del monitor y espera
        a que finalice completamente su ejecución.
        """
        # HECHO TODO E12: implementar `ServicioIdiomas.detener_monitor`
        if self._monitor is not None:
            self._monitor.detener()

            # Si continúa activo después de la espera inicial,
            # espera su finalización antes de continuar.
            if self._monitor.is_alive():
                self._monitor.join()

    @property
    def monitor(self) -> "ServicioIdiomas.Monitor | None":
        """Devuelve la referencia al monitor mediante una propiedad
        de solo lectura, o None si todavía no se ha creado.
        """
        return self._monitor

    # ---------------------------------------------------------------- respaldo
    def respaldar(self, ruta: str | Path) -> int:
        """Genera un respaldo de las inscripciones mediante pickle.

        Protege la operación con un candado y delega la serialización
        al módulo de respaldo. Devuelve la cantidad guardada.
        """
        # HECHO TODO E14: implementar `ServicioIdiomas.respaldar`
        with self._candado:
            return respaldo.respaldar(ruta, self._repo_inscripciones.todos())

    def restaurar(self, ruta: str) -> int:
        """Recupera las inscripciones y sus objetos relacionados."""
        inscripciones = respaldo.restaurar(ruta)

        with self._candado:
            for inscripcion in inscripciones:

                # Guarda el alumno.
                self._repo_alumnos.guardar(inscripcion.alumno)

                # Guarda los cursos relacionados.
                for linea in inscripcion.lineas:
                    self._repo_cursos.guardar(linea.curso)

                # Guarda la inscripción y sus líneas.
                self._repo_inscripciones.guardar(inscripcion)

            # Reconstruye el catálogo con los cursos almacenados en SQLite.
            self.catalogo = OfertaAcademica(*self._repo_cursos.todos())

        return len(inscripciones)

    # ---------------------------------------------------------------- reportes
    def conteo_por_estado(self) -> dict[str, int]:
        """Número de inscripciones por estado (los 4 estados siempre presentes).

        Inicializa los contadores en cero para incluir incluso
        aquellos estados que no tienen inscripciones asociadas.
        """
        # HECHO TODO E16: implementar `ServicioIdiomas.conteo_por_estado`
        conteo = dict.fromkeys(Inscripcion.TRANSICIONES, 0)

        for inscripcion in self.inscripciones():
            conteo[inscripcion.estado] += 1

        return conteo

    def ingresos_por_tipo(self) -> dict[str, float]:
        """Suma de importes de inscripciones CERRADAS agrupada por tipo de curso.

        Aplica el descuento correspondiente al nivel del alumno
        y acumula los ingresos de cada tipo de curso.
        """
        # HECHO TODO E16: implementar `ServicioIdiomas.ingresos_por_tipo`
        ingresos: dict[str, float] = {}

        for inscripcion in self.inscripciones(Inscripcion.CERRADA):
            for linea in inscripcion.lineas:
                tipo = linea.curso.tipo

                # Calcula el importe de la línea aplicando el descuento.
                importe = linea.importe() * (1 - inscripcion.alumno.descuento())

                ingresos[tipo] = ingresos.get(tipo, 0.0) + importe

        # Redondea los ingresos acumulados a dos decimales.
        return {tipo: round(valor, 2) for tipo, valor in ingresos.items()}

    def top_cursos(self, n: int = 3) -> list[tuple[str, int]]:
        """Los ``n`` cursos más usados (clave, días acumulados), descendente.

        Acumula los días contratados de cada curso y devuelve
        los primeros n resultados ordenados de mayor a menor.
        """
        # HECHO TODO E16: implementar `ServicioIdiomas.top_cursos`
        conteo: dict[str, int] = {}

        for inscripcion in self.inscripciones():
            for linea in inscripcion.lineas:
                clave = linea.curso.clave
                conteo[clave] = conteo.get(clave, 0) + linea.dias

        return sorted(conteo.items(), key=lambda t: t[1], reverse=True)[:n]

    def ticket_promedio(self) -> float:
        """Promedio del total de las inscripciones CERRADAS (0.0 si no hay).

        Considera únicamente las inscripciones cerradas y utiliza
        el total calculado por cada inscripción.
        """
        # HECHO TODO E16: implementar `ServicioIdiomas.ticket_promedio`
        inscripciones = self.inscripciones(Inscripcion.CERRADA)

        # Evita una división entre cero cuando no existen inscripciones cerradas.
        if not inscripciones:
            return 0.0

        return sum(i.total() for i in inscripciones) / len(inscripciones)
