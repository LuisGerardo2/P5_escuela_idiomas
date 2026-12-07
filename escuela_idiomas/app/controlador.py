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

# Alias de tipo que representa una fila de datos para la interfaz gráfica.
Fila = dict[str, str]

# Relaciona los prefijos de los cursos con su descripción
# y el atributo específico de cada subtipo.
TIPOS: dict[str, str] = {
    "PRE": "Presencial (horas_semana)",
    "LIN": "EnLinea (sesiones)",
    "INT": "Intensivo (nivel_mcer)",
}

# Estados disponibles para las inscripciones.
ESTADOS: tuple[str, ...] = ("ABIERTA", "EN_CURSO", "CERRADA", "CANCELADA")


class Controlador:
    """Adaptador de la UI: traduce eventos de interfaz a casos de uso.

    Recibe los datos de la interfaz, invoca las operaciones correspondientes
    y transforma los objetos del dominio en datos simples para su presentación.
    """

    def __init__(self, servicio: ServicioIdiomas) -> None:
        """Almacena la referencia al servicio y suscribe un oyente
        para recibir los eventos generados por el sistema.
        """
        self._s = servicio

        # Utiliza una cola segura entre hilos para comunicar
        # los eventos del servicio a la interfaz gráfica.
        self.eventos = OyenteCola()
        servicio.suscribir(self.eventos)

    def cursos(self) -> list[Fila]:
        """Recupera los cursos ordenados por clave y transforma
        sus atributos en filas para mostrarlos en la interfaz.
        """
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
        """Recupera las líneas de una inscripción para mostrar
        los cursos contratados, sus días e importes.

        Raises:
            ValueError: si la inscripción no existe.
        """
        # Busca la primera inscripción que coincida con la clave.
        t = next((t for t in self._s.inscripciones() if t.clave == clave), None)

        if t is None:
            raise ValueError("Inscripción inexistente")

        # Transforma las líneas en filas numeradas para su presentación.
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
        """Filtra los cursos según su nombre, tipo y precio máximo.

        Construye los criterios proporcionados por la interfaz y delega
        la búsqueda al catálogo, donde se combinan mediante Regla.
        """
        criterios: dict[str, object] = {"texto": texto}

        # Agrega únicamente los criterios de filtrado seleccionados.
        if tipo != "Todos":
            criterios["tipo"] = tipo

        if maximo is not None:
            criterios["precio_max"] = maximo

        # Desempaqueta los criterios y ordena los resultados por clave.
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
        """Consulta las acciones disponibles para una inscripción.

        Devuelve las transiciones de estado permitidas y un booleano
        que indica si se pueden agregar nuevas líneas.
        """
        # Si no hay una inscripción seleccionada, deshabilita las acciones.
        if not clave:
            return (), False

        t = next((t for t in self._s.inscripciones() if t.clave == clave), None)

        if t is None:
            return (), False

        # Consulta las transiciones definidas en el dominio para evitar
        # duplicar las reglas de negocio en la interfaz.
        return Inscripcion.TRANSICIONES[t.estado], t.estado == Inscripcion.ABIERTA

    def alumnos(self) -> list[Fila]:
        """Recupera los alumnos registrados y convierte sus datos
        en filas para mostrarlos en la interfaz.
        """
        return [
            {"clave": a.clave, "nombre": a.nombre, "correo": a.correo, "nivel": str(a.nivel)}
            for a in self._s.alumnos()
        ]

    def inscripciones(self) -> list[Fila]:
        """Recupera las inscripciones y prepara sus datos generales,
        incluyendo la cantidad de líneas y el total correspondiente.
        """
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

    def respaldar(self, ruta: str) -> int:
        return self._s.respaldar(ruta)

    def restaurar(self, ruta: str) -> int:
        """Solicita al servicio restaurar las inscripciones."""
        return self._s.restaurar(ruta)

    def alta_curso(self, tipo: str, nombre: str, precio: float, valor: int) -> str:
        """Crea un curso del subtipo indicado, solicita su registro
        al servicio y devuelve la clave generada.
        """
        e = Curso.crear(tipo, nombre, precio, valor)
        self._s.registrar_curso(e)
        return e.clave

    def alta_alumno(self, nombre: str, correo: str, nivel: str) -> str:
        """Crea un alumno con el nivel correspondiente, solicita
        su registro al servicio y devuelve la clave generada.
        """
        a = Alumno(nombre, correo, Nivel.desde_nombre(nivel))
        self._s.registrar_alumno(a)
        return a.clave

    def abrir(self, clave_alumno: str) -> str:
        """Solicita la apertura de una inscripción para el alumno
        indicado y devuelve su clave.
        """
        return self._s.abrir(clave_alumno).clave

    def agregar(self, clave_inscripcion: str, clave_curso: str, dias: int) -> None:
        """Solicita al servicio agregar un curso a una inscripción
        con la cantidad de días indicada.
        """
        self._s.agregar_linea(clave_inscripcion, clave_curso, dias)

    def cambiar(self, clave_inscripcion: str, estado: str) -> None:
        """Solicita un cambio de estado, delegando al servicio
        y al dominio la validación de la transición.
        """
        self._s.cambiar_estado(clave_inscripcion, estado)

    def revisar(self) -> tuple[int, int]:
        """Ejecuta manualmente las reglas del monitor y devuelve
        la cantidad de cancelaciones y alertas generadas.
        """
        return self._s.revisar()

    def reportes(self) -> dict[str, str]:
        """Recupera los reportes generados por el servicio
        y convierte sus resultados en texto para la interfaz.
        """
        return {
            "Conteo por estado": str(self._s.conteo_por_estado()),
            "Ingresos por tipo": str(self._s.ingresos_por_tipo()),
            "Top cursos": str(self._s.top_cursos()),
            "Ticket promedio": f"{self._s.ticket_promedio():.2f}",
        }

    def pendientes(self) -> list[str]:
        """Eventos acumulados por otros hilos (se consumen en el hilo de la UI).

        Recupera los eventos pendientes de la cola y los transforma
        en mensajes de texto para mostrarlos en la interfaz gráfica.
        """
        return [f"{e}: {d}" for e, d in self.eventos.pendientes()]


def poblar_demo(servicio: ServicioIdiomas) -> None:
    """Datos mínimos exigidos: 6 cursos, 3 alumnos y 4 inscripciones (una por estado).

    Genera datos de ejemplo para demostrar el funcionamiento del sistema
    sin necesidad de registrarlos manualmente desde la interfaz.
    """
    # Evita volver a cargar los datos de ejemplo si ya existen cursos.
    if servicio.catalogo.todos():
        return

    # Crea dos cursos de cada subtipo.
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

    # Crea un alumno por cada nivel disponible para demostrar
    # la aplicación de los diferentes descuentos.
    actores = [
        Alumno.desde_texto("Sofía Torres;sofia0@ejemplo.mx;BASICO"),
        Alumno.desde_texto("Diego Ruiz;diego1@ejemplo.mx;PLATA"),
        Alumno.desde_texto("Valeria Cruz;valeria2@ejemplo.mx;ORO"),
    ]

    for a in actores:
        servicio.registrar_alumno(a)

    # Inscripción abierta con una línea.
    abierta = servicio.abrir(actores[0].clave)
    servicio.agregar_linea(abierta.clave, ejemplos[0].clave, 1)

    # Inscripción en curso con una línea.
    en_curso = servicio.abrir(actores[1].clave)
    servicio.agregar_linea(en_curso.clave, ejemplos[2].clave, 2)
    servicio.cambiar_estado(en_curso.clave, "EN_CURSO")

    # Inscripción cerrada con dos líneas para generar ingresos
    # y permitir la consulta de los reportes.
    cerrada = servicio.abrir(actores[2].clave)
    servicio.agregar_linea(cerrada.clave, ejemplos[4].clave, 3)
    servicio.agregar_linea(cerrada.clave, ejemplos[1].clave, 1)
    servicio.cambiar_estado(cerrada.clave, "EN_CURSO")
    servicio.cambiar_estado(cerrada.clave, "CERRADA")

    # Inscripción cancelada sin líneas.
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
    """Reloj de ejemplo desplazado; útil para observar el monitor en la UI.

    Simula una fecha posterior al plazo establecido para facilitar
    las pruebas de antigüedad sin esperar el transcurso real de los días.
    """
    return date.today() + timedelta(days=ServicioIdiomas.PLAZO + 1)
