"""E13. Conexión SQLite, esquema y transacciones como context manager.

Referencias: p21_contexto1.py y p22_contexto2.py (``@contextmanager``),
p23_contexto3.py (adquirir y liberar un recurso). Biblioteca: ``sqlite3``
(estándar). Investigación del estudiante: ``row_factory``, ``PRAGMA``,
``executemany`` e ``INSERT ... ON CONFLICT`` en la documentación de sqlite3.
"""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

from escuela_idiomas.modelo.elemento import Curso

DDL = DDL = """
            CREATE TABLE IF NOT EXISTS cursos (
                                                  clave        TEXT PRIMARY KEY CHECK (length(clave) = 8),
                tipo         TEXT NOT NULL CHECK (tipo IN ('PRE', 'LIN', 'INT')),
                nombre       TEXT NOT NULL CHECK (length(trim(nombre)) > 0),
                precio_base  REAL NOT NULL CHECK (precio_base > 0),
                atributo     INTEGER NOT NULL
                );

            CREATE TABLE IF NOT EXISTS alumnos (
                                                   clave   TEXT PRIMARY KEY CHECK (length(clave) = 8),
                nombre  TEXT NOT NULL,
                correo  TEXT NOT NULL UNIQUE,
                nivel   TEXT NOT NULL CHECK (nivel IN ('BASICO', 'PLATA', 'ORO'))
                );

            CREATE TABLE IF NOT EXISTS inscripciones (
                                                         clave     TEXT PRIMARY KEY CHECK (length(clave) = 8),
                alumno    TEXT NOT NULL REFERENCES alumnos(clave),
                fecha     TEXT NOT NULL,
                estado    TEXT NOT NULL
                CHECK (estado IN ('ABIERTA', 'EN_CURSO', 'CERRADA', 'CANCELADA')),
                alertada  INTEGER NOT NULL DEFAULT 0 CHECK (alertada IN (0, 1))
                );

            CREATE TABLE IF NOT EXISTS lineas (
                                                  inscripcion TEXT NOT NULL REFERENCES inscripciones(clave)
                ON DELETE CASCADE ON UPDATE CASCADE,
                curso TEXT NOT NULL REFERENCES cursos(clave)
                ON DELETE RESTRICT ON UPDATE CASCADE,
                dias INTEGER NOT NULL CHECK(typeof(dias)='integer' AND dias>=1),
                PRIMARY KEY (inscripcion, curso)
                ); \
            """


def abrir(ruta: str) -> sqlite3.Connection:
    """Abre la base, activa llaves foráneas, configura ``row_factory`` y crea el esquema."""
    #HECHO TODO E13: implementar `abrir`

    con = sqlite3.connect(ruta, check_same_thread=False)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys=ON")
    con.executescript(DDL)
    return con


@contextmanager
def transaccion(con: sqlite3.Connection) -> Iterator[sqlite3.Connection]:
    """Unidad de trabajo: ``commit`` al salir bien, ``rollback`` ante excepción."""
    #HECHO TODO E13: implementar `transaccion`
    with con:
            yield con


