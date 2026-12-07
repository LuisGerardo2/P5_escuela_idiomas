"""E13. Conexión SQLite, esquema y transacciones como context manager.

Referencias: p21_contexto1.py y p22_contexto2.py (``@contextmanager``),
p23_contexto3.py (adquirir y liberar un recurso). Biblioteca: ``sqlite3``
(estándar). Investigación del estudiante: ``row_factory``, ``PRAGMA``,
``executemany`` e ``INSERT ... ON CONFLICT`` en la documentación de sqlite3.
"""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

# Esquema de la base de datos que define las tablas, sus relaciones
# y las restricciones necesarias para mantener la integridad de los datos.
DDL = """
            -- Almacena los tres subtipos de cursos en una misma tabla.
            CREATE TABLE IF NOT EXISTS cursos (
                                                  clave        TEXT PRIMARY KEY CHECK (length(clave) = 8),
                tipo         TEXT NOT NULL CHECK (tipo IN ('PRE', 'LIN', 'INT')),
                nombre       TEXT NOT NULL CHECK (length(trim(nombre)) > 0),
                precio_base  REAL NOT NULL CHECK (precio_base > 0),
                atributo     INTEGER NOT NULL
                );

            -- Almacena los alumnos y garantiza que su correo sea único.
            CREATE TABLE IF NOT EXISTS alumnos (
                                                   clave   TEXT PRIMARY KEY CHECK (length(clave) = 8),
                nombre  TEXT NOT NULL,
                correo  TEXT NOT NULL UNIQUE,
                nivel   TEXT NOT NULL CHECK (nivel IN ('BASICO', 'PLATA', 'ORO'))
                );

            -- Relaciona cada inscripción con un alumno y almacena
            -- su fecha, estado y si ya fue alertada por el monitor.
            CREATE TABLE IF NOT EXISTS inscripciones (
                                                         clave     TEXT PRIMARY KEY CHECK (length(clave) = 8),
                alumno    TEXT NOT NULL REFERENCES alumnos(clave),
                fecha     TEXT NOT NULL,
                estado    TEXT NOT NULL
                CHECK (estado IN ('ABIERTA', 'EN_CURSO', 'CERRADA', 'CANCELADA')),
                alertada  INTEGER NOT NULL DEFAULT 0 CHECK (alertada IN (0, 1))
                );

            -- Representa la composición entre inscripción y línea.
            -- CASCADE elimina las líneas cuando se elimina su inscripción.
            -- RESTRICT impide eliminar cursos asociados a una línea.
            -- La clave primaria compuesta evita repetir un curso
            -- dentro de una misma inscripción.
            CREATE TABLE IF NOT EXISTS lineas (
                                                  inscripcion TEXT NOT NULL REFERENCES inscripciones(clave)
                ON DELETE CASCADE ON UPDATE CASCADE,
                curso TEXT NOT NULL REFERENCES cursos(clave)
                ON DELETE RESTRICT ON UPDATE CASCADE,
                dias INTEGER NOT NULL CHECK(typeof(dias)='integer' AND dias BETWEEN 1 AND 7),
                PRIMARY KEY (inscripcion, curso)
                ); \
            """


def abrir(ruta: str) -> sqlite3.Connection:
    """Abre la base, activa llaves foráneas, configura ``row_factory`` y crea el esquema.

    Devuelve una conexión configurada para ser utilizada por los
    repositorios del sistema.
    """
    # HECHO TODO E13: implementar `abrir`

    # Permite utilizar la conexión desde diferentes hilos,
    # dejando la sincronización bajo responsabilidad del servicio.
    con = sqlite3.connect(ruta, check_same_thread=False)

    # Permite acceder a los valores de una fila mediante
    # el nombre de sus columnas.
    con.row_factory = sqlite3.Row

    # Activa las restricciones de integridad referencial de SQLite.
    con.execute("PRAGMA foreign_keys=ON")

    # Ejecuta las sentencias SQL para crear las tablas si no existen.
    con.executescript(DDL)

    return con


@contextmanager
def transaccion(con: sqlite3.Connection) -> Iterator[sqlite3.Connection]:
    """Unidad de trabajo: ``commit`` al salir bien, ``rollback`` ante excepción.

    Permite agrupar operaciones SQL dentro de un bloque with,
    confirmando los cambios si finaliza correctamente o revirtiéndolos
    si ocurre una excepción.
    """
    # HECHO TODO E13: implementar `transaccion`

    # Delega el manejo de commit y rollback al context manager
    # de la conexión SQLite.
    with con:
        yield con
