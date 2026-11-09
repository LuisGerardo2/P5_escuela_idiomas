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
        # TODO E13: implementar `RepositorioCurso.guardar`
        raise NotImplementedError

    def guardar_varios(self, objetos: list[Curso]) -> None:
        """Inserción masiva con ``executemany``."""
        # TODO E13: implementar `RepositorioCurso.guardar_varios`
        raise NotImplementedError

    def obtener(self, clave: str) -> Curso | None:
        # TODO E13: implementar `RepositorioCurso.obtener`
        raise NotImplementedError

    def todos(self) -> list[Curso]:
        # TODO E13: implementar `RepositorioCurso.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Curso:
        """Reconstrucción polimórfica por la columna ``tipo``."""
        # TODO E13: implementar `RepositorioCurso._mapear`
        raise NotImplementedError


class RepositorioAlumno(Repositorio[Alumno]):
    """Persistencia de alumnos."""

    def guardar(self, objeto: Alumno) -> None:
        # TODO E13: implementar `RepositorioAlumno.guardar`
        raise NotImplementedError

    def obtener(self, clave: str) -> Alumno | None:
        # TODO E13: implementar `RepositorioAlumno.obtener`
        raise NotImplementedError

    def todos(self) -> list[Alumno]:
        # TODO E13: implementar `RepositorioAlumno.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Alumno:
        # TODO E13: implementar `RepositorioAlumno._mapear`
        raise NotImplementedError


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
        # TODO E13: implementar `RepositorioInscripcion.guardar`
        raise NotImplementedError

    def obtener(self, clave: str) -> Inscripcion | None:
        # TODO E13: implementar `RepositorioInscripcion.obtener`
        raise NotImplementedError

    def todos(self) -> list[Inscripcion]:
        # TODO E13: implementar `RepositorioInscripcion.todos`
        raise NotImplementedError

    def _mapear(self, fila: sqlite3.Row) -> Inscripcion:
        """Reconstruye la transacción, su alumno y sus líneas."""
        # TODO E13: implementar `RepositorioInscripcion._mapear`
        raise NotImplementedError
