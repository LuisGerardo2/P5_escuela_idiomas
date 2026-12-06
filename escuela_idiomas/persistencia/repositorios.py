"""E13. Repositorios SQLite con SQL explícito y mapeo de filas.

Referencias: jerarquia06.py (contrato abstracto), elemento.py
(reconstrucción polimórfica con ``Curso.crear``).
"""

import sqlite3
from abc import ABC, abstractmethod
from datetime import date

from ..modelo.actor import Alumno, Nivel
from ..modelo.elemento import Curso
from ..modelo.transaccion import Inscripcion
from .conexion import transaccion


class Repositorio[T](ABC):
    """Contrato genérico de repositorio (la anotación ``[T]`` es sólo de tipos)."""

    def __init__(self, con: sqlite3.Connection) -> None:
        self._con = con

    @abstractmethod
    def guardar(self, objeto: T) -> None:
        """Inserta o actualiza (upsert)."""

    @abstractmethod
    def obtener(self, clave: str) -> T | None:
        """Busca por clave."""

    @abstractmethod
    def todos(self) -> list[T]:
        """Recupera todos."""

    @abstractmethod
    def _mapear(self, fila: sqlite3.Row) -> T:
        """Convierte una fila en objeto."""


class RepositorioCurso(Repositorio[Curso]):
    """Persistencia de cursos (los tres subtipos en una tabla)."""

    _UPSERT = (
        "INSERT INTO cursos (clave, tipo, nombre, precio_base, atributo) "
        "VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT(clave) DO UPDATE SET nombre = excluded.nombre, "
        "precio_base = excluded.precio_base, atributo = excluded.atributo"
    )

    @staticmethod
    def _parametros(e: Curso) -> tuple[str, str, str, float, int]:
        return (e.clave, e.tipo, e.nombre, e.precio_base, e.valor_atributo())

    def guardar(self, objeto: Curso) -> None:
        #HECHO TODO E13: implementar `RepositorioCurso.guardar`
        with transaccion(self._con) as con:
            con.execute(self._UPSERT,RepositorioCurso._parametros(objeto))

    def guardar_varios(self, objetos: list[Curso]) -> None:
        """Inserción masiva con ``executemany``."""
        #HECHO TODO E13: implementar `RepositorioCurso.guardar_varios`
        with transaccion(self._con) as con:
            con.executemany(self._UPSERT,[RepositorioCurso._parametros(e) for e in objetos])

    def obtener(self, clave: str) -> Curso | None:
        #HECHO TODO E13: implementar `RepositorioCurso.obtener`
        curso =self._con.execute("SELECT * FROM cursos WHERE clave=?",(clave,)).fetchone()
        return self._mapear(curso) if curso is not None else None

    def todos(self) -> list[Curso]:
        #HECHO TODO E13: implementar `RepositorioCurso.todos`
        return [self._mapear(f) for f in self._con.execute("SELECT * FROM cursos ORDER BY rowid")]

    def _mapear(self, fila: sqlite3.Row) -> Curso:
        """Reconstrucción polimórfica por la columna ``tipo``."""
        #HECHO TODO E13: implementar `RepositorioCurso._mapear`
        return Curso.crear(fila["tipo"], fila["nombre"], fila["precio_base"], fila["atributo"], fila["clave"])


class RepositorioAlumno(Repositorio[Alumno]):
    """Persistencia de alumnos."""

    def guardar(self, objeto: Alumno) -> None:
        #HECHO TODO E13: implementar `RepositorioAlumno.guardar`
        with transaccion(self._con) as con:
            con.execute("INSERT INTO alumnos VALUES (?,?,?,?) ON CONFLICT(clave) DO UPDATE SET "
                        "nombre=excluded.nombre, correo=excluded.correo, nivel=excluded.nivel",
                        (objeto.clave, objeto.nombre, objeto.correo, str(objeto.nivel)))


    def obtener(self, clave: str) -> Alumno | None:
        #HECHO TODO E13: implementar `RepositorioAlumno.obtener`
        alumno = self._con.execute("SELECT * FROM alumnos WHERE clave=?", (clave,)).fetchone()
        return self._mapear(alumno) if alumno is not None else None

    def todos(self) -> list[Alumno]:
        #HECHO TODO E13: implementar `RepositorioAlumno.todos`
        return [self._mapear(f) for f in self._con.execute("SELECT * FROM alumnos ORDER BY rowid")]

    def _mapear(self, fila: sqlite3.Row) -> Alumno:
        #HECHO TODO E13: implementar `RepositorioAlumno._mapear`
        return Alumno(fila["nombre"], fila["correo"], Nivel.desde_nombre(fila["nivel"]), fila["clave"])


class RepositorioInscripcion(Repositorio[Inscripcion]):
    """Persistencia de inscripciones y sus líneas (composición)."""

    def __init__(
        self,
        con: sqlite3.Connection,
        repo_cursos: RepositorioCurso,
        repo_alumnos: RepositorioAlumno,
    ) -> None:
        super().__init__(con)
        self._repo_cursos = repo_cursos
        self._repo_alumnos = repo_alumnos

    def guardar(self, objeto: Inscripcion) -> None:
        """Upsert de la transacción y reemplazo de sus líneas en UNA transacción."""
        #HECHO TODO E13: implementar `RepositorioInscripcion.guardar`
        with transaccion(self._con) as con:
            con.execute(
                "INSERT INTO inscripciones (clave, alumno, fecha, estado, alertada) "
                "VALUES (?, ?, ?, ?, ?) ON CONFLICT(clave) DO UPDATE SET "
                "estado=excluded.estado, alertada=excluded.alertada",
                (objeto.clave, objeto.alumno.clave, objeto.fecha.isoformat(),
                 objeto.estado, objeto.alertada)
            )

            con.execute(
                "DELETE FROM lineas WHERE inscripcion=?",
                (objeto.clave,)
            )

            con.executemany(
                "INSERT INTO lineas(inscripcion, curso, dias) VALUES (?, ?, ?)",
                [
                    (objeto.clave, linea.curso.clave, linea.dias)
                    for linea in objeto.lineas
                ]
            )

    def obtener(self, clave: str) -> Inscripcion | None:
        #HECHO TODO E13: implementar `RepositorioInscripcion.obtener`
        inscripcion = self._con.execute("SELECT * FROM inscripciones WHERE clave=?", (clave,)).fetchone()
        return self._mapear(inscripcion) if inscripcion is not None else None

    def todos(self) -> list[Inscripcion]:
        #HECHO TODO E13: implementar `RepositorioInscripcion.todos`
        return [self._mapear(f) for f in self._con.execute("SELECT * FROM inscripciones ORDER BY rowid")]

    def _mapear(self, fila: sqlite3.Row) -> Inscripcion:
        """Reconstruye la transacción, su alumno y sus líneas."""
        #HECHO TODO E13: implementar `RepositorioInscripcion._mapear`
        alumno = self._repo_alumnos.obtener(fila["alumno"])

        if alumno is None:
            raise ValueError("Alumno inexistente")

        inscripcion = Inscripcion(
            alumno,
            date.fromisoformat(fila["fecha"]),
            fila["clave"],
            fila["estado"],
            bool(fila["alertada"])
        )

        for linea in self._con.execute(
                "SELECT * FROM lineas WHERE inscripcion=?",
                (inscripcion.clave,)
        ):
            curso = self._repo_cursos.obtener(linea["curso"])

            if curso is None:
                raise ValueError("Curso inexistente")

            inscripcion._restaurar_linea(curso, linea["dias"])

        return inscripcion
