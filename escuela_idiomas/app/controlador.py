"""Capa de aplicación: puerto único entre la UI y el servicio.

La UI (escritorio o web) SÓLO importa este módulo: recibe y entrega tipos
simples (``str``, ``int``, ``float``, ``dict``) y nunca toca ``sqlite3``.
"""

from datetime import date, timedelta

from ..eventos.oyentes import OyenteCola
from ..modelo.actor import Alumno, Nivel
from ..modelo.elemento import Curso
from ..modelo.transaccion import Inscripcion
from ..servicio.servicio import ServicioIdiomas

Fila = dict[str, str]

TIPOS: dict[str, str] = {
    "PRE": "Presencial (horas_semana)",
    "LIN": "EnLinea (sesiones)",
    "INT": "Intensivo (nivel_mcer)",
}
ESTADOS: tuple[str, ...] = ("ABIERTA", "EN_CURSO", "CERRADA", "CANCELADA")


class Controlador:
    """Adaptador de la UI: traduce eventos de interfaz a casos de uso."""

    def __init__(self, servicio: ServicioIdiomas) -> None:
        self._s = servicio
        self.eventos = OyenteCola()
        servicio.suscribir(self.eventos)

    def cursos(self) -> list[Fila]:
        return [
            {
                "clave": e.clave,
                "tipo": e.tipo,
                "nombre": e.nombre,
                "precio": f"{e.precio_base:.2f}",
                "atributo": str(e.valor_atributo()),
            }
            for e in self._s.catalogo.ordenados("clave")
        ]

    def detalle_inscripcion(self, clave: str) -> list[Fila]:
        t = next((t for t in self._s.inscripciones() if t.clave == clave), None)
        if t is None:
            raise ValueError("Inscripción inexistente")
        return [
            {
                "clave": str(i),
                "nombre": linea.curso.nombre,
                "tipo": linea.curso.tipo,
                "atributo": str(linea.curso.valor_atributo()),
                "dias": str(linea.dias),
                "importe": f"{linea.importe():.2f}",
            }
            for i, linea in enumerate(t.lineas, 1)
        ]

    def filtrar_cursos(self, texto: str, tipo: str, maximo: float | None) -> list[Fila]:
        criterios: dict[str, object] = {"texto": texto}
        if tipo != "Todos":
            criterios["tipo"] = tipo
        if maximo is not None:
            criterios["precio_max"] = maximo
        cursos = sorted(self._s.catalogo.buscar(**criterios), key=lambda e: e.clave)
        return [
            {
                "clave": e.clave,
                "tipo": e.tipo,
                "nombre": e.nombre,
                "precio": f"{e.precio_base:.2f}",
                "atributo": str(e.valor_atributo()),
            }
            for e in cursos
        ]

    def acciones_inscripcion(self, clave: str) -> tuple[tuple[str, ...], bool]:
        if not clave:
            return (), False
        t = next((t for t in self._s.inscripciones() if t.clave == clave), None)
        if t is None:
            return (), False
        return Inscripcion.TRANSICIONES[t.estado], t.estado == Inscripcion.ABIERTA

    def alumnos(self) -> list[Fila]:
        return [
            {"clave": a.clave, "nombre": a.nombre, "correo": a.correo, "nivel": str(a.nivel)}
            for a in self._s.alumnos()
        ]

    def inscripciones(self) -> list[Fila]:
        return [
            {
                "clave": t.clave,
                "alumno": t.alumno.nombre,
                "fecha": t.fecha.isoformat(),
                "estado": t.estado,
                "lineas": str(len(t.lineas)),
                "total": f"{t.total():.2f}",
            }
            for t in self._s.inscripciones()
        ]

    def alta_curso(self, tipo: str, nombre: str, precio: float, valor: int) -> str:
        e = Curso.crear(tipo, nombre, precio, valor)
        self._s.registrar_curso(e)
        return e.clave

    def alta_alumno(self, nombre: str, correo: str, nivel: str) -> str:
        a = Alumno(nombre, correo, Nivel.desde_nombre(nivel))
        self._s.registrar_alumno(a)
        return a.clave

    def abrir(self, clave_alumno: str) -> str:
        return self._s.abrir(clave_alumno).clave

    def agregar(self, clave_inscripcion: str, clave_curso: str, dias: int) -> None:
        self._s.agregar_linea(clave_inscripcion, clave_curso, dias)

    def cambiar(self, clave_inscripcion: str, estado: str) -> None:
        self._s.cambiar_estado(clave_inscripcion, estado)

    def revisar(self) -> tuple[int, int]:
        return self._s.revisar()

    def reportes(self) -> dict[str, str]:
        return {
            "Conteo por estado": str(self._s.conteo_por_estado()),
            "Ingresos por tipo": str(self._s.ingresos_por_tipo()),
            "Top cursos": str(self._s.top_cursos()),
            "Ticket promedio": f"{self._s.ticket_promedio():.2f}",
        }

    def pendientes(self) -> list[str]:
        """Eventos acumulados por otros hilos (se consumen en el hilo de la UI)."""
        return [f"{e}: {d}" for e, d in self.eventos.pendientes()]


def poblar_demo(servicio: ServicioIdiomas) -> None:
    """Datos mínimos exigidos: 6 cursos, 3 alumnos y 4 inscripciones (una por estado)."""
    if servicio.catalogo.todos():
        return
    ejemplos = [
        Curso.crear("PRE", "Inglés A2 sabatino", 90.0, 4),
        Curso.crear("PRE", "Francés B1", 110.0, 6),
        Curso.crear("LIN", "Alemán A1 en línea", 70.0, 24),
        Curso.crear("LIN", "Italiano conversación", 60.0, 12),
        Curso.crear("INT", "Inglés intensivo verano", 200.0, 3),
        Curso.crear("INT", "Japonés intensivo", 240.0, 2),
    ]
    for e in ejemplos:
        servicio.registrar_curso(e)
    actores = [
        Alumno.desde_texto("Sofía Torres;sofia0@ejemplo.mx;BASICO"),
        Alumno.desde_texto("Diego Ruiz;diego1@ejemplo.mx;PLATA"),
        Alumno.desde_texto("Valeria Cruz;valeria2@ejemplo.mx;ORO"),
    ]
    for a in actores:
        servicio.registrar_alumno(a)
    abierta = servicio.abrir(actores[0].clave)
    servicio.agregar_linea(abierta.clave, ejemplos[0].clave, 1)
    en_curso = servicio.abrir(actores[1].clave)
    servicio.agregar_linea(en_curso.clave, ejemplos[2].clave, 2)
    servicio.cambiar_estado(en_curso.clave, "EN_CURSO")
    cerrada = servicio.abrir(actores[2].clave)
    servicio.agregar_linea(cerrada.clave, ejemplos[4].clave, 3)
    servicio.agregar_linea(cerrada.clave, ejemplos[1].clave, 1)
    servicio.cambiar_estado(cerrada.clave, "EN_CURSO")
    servicio.cambiar_estado(cerrada.clave, "CERRADA")
    cancelada = servicio.abrir(actores[0].clave)
    servicio.cambiar_estado(cancelada.clave, "CANCELADA")


"""
    # Inscripción abierta sin líneas para probar la cancelación.
    abierta_antigua = servicio.abrir(
        actores[0].clave,
        date.today() - timedelta(days=2),
    )

    # Inscripción en curso para probar la alerta.
    en_curso_antigua = servicio.abrir(
        actores[1].clave,
        date.today() - timedelta(days=8),
    )

    servicio.agregar_linea(
        en_curso_antigua.clave,
        ejemplos[2].clave,
        2,
    )

    servicio.cambiar_estado(
        en_curso_antigua.clave,
        "EN_CURSO",
    )"""


def reloj_demo() -> date:
    """Reloj de ejemplo desplazado; útil para observar el monitor en la UI."""
    return date.today() + timedelta(days=ServicioIdiomas.PLAZO + 1)
