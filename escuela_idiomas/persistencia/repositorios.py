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
    """Contrato genérico de repositorio (la anotación ``[T]`` es sólo de tipos).

    Define las operaciones comunes de persistencia que deben implementar
    los repositorios de las diferentes entidades del dominio.
    """

    def __init__(self, con: sqlite3.Connection) -> None:
        """Almacena la referencia a la conexión con la base de datos."""
        self._con = con

    @abstractmethod
    def guardar(self, objeto: T) -> None:
        """Inserta o actualiza (upsert).

        Permite persistir un objeto nuevo o actualizar uno existente.
        """

    @abstractmethod
    def obtener(self, clave: str) -> T | None:
        """Busca por clave.

        Devuelve el objeto correspondiente o None si no existe.
        """

    @abstractmethod
    def todos(self) -> list[T]:
        """Recupera todos.

        Devuelve una lista con los objetos almacenados.
        """

    @abstractmethod
    def _mapear(self, fila: sqlite3.Row) -> T:
        """Convierte una fila en objeto.

        Cada repositorio define cómo reconstruir su entidad
        a partir de los datos almacenados en SQLite.
        """


class RepositorioCurso(Repositorio[Curso]):
    """Persistencia de cursos (los tres subtipos en una tabla).

    Utiliza la columna tipo para identificar el subtipo de curso
    y reconstruirlo mediante su fábrica.
    """

    # Sentencia reutilizable para insertar cursos o actualizar sus datos
    # cuando ya existe un registro con la misma clave.
    _UPSERT = (
        "INSERT INTO cursos (clave, tipo, nombre, precio_base, atributo) "
        "VALUES (?, ?, ?, ?, ?) "
        "ON CONFLICT(clave) DO UPDATE SET nombre = excluded.nombre, "
        "precio_base = excluded.precio_base, atributo = excluded.atributo"
    )

    @staticmethod
    def _parametros(e: Curso) -> tuple[str, str, str, float, int]:
        """Convierte los atributos del curso en una tupla de parámetros
        para ejecutar la sentencia SQL de inserción o actualización.
        """
        return (e.clave, e.tipo, e.nombre, e.precio_base, e.valor_atributo())

    def guardar(self, objeto: Curso) -> None:
        """Inserta o actualiza un curso dentro de una transacción."""
        # HECHO TODO E13: implementar `RepositorioCurso.guardar`
        with transaccion(self._con) as con:
            con.execute(self._UPSERT, RepositorioCurso._parametros(objeto))

    def guardar_varios(self, objetos: list[Curso]) -> None:
        """Inserción masiva con ``executemany``.

        Permite guardar varios cursos dentro de una misma transacción,
        reutilizando la sentencia SQL y el mapeo de parámetros.
        """
        # HECHO TODO E13: implementar `RepositorioCurso.guardar_varios`
        with transaccion(self._con) as con:
            con.executemany(self._UPSERT, [RepositorioCurso._parametros(e) for e in objetos])

    def obtener(self, clave: str) -> Curso | None:
        """Consulta un curso por su clave y reconstruye el objeto
        si existe un registro correspondiente.
        """
        # HECHO TODO E13: implementar `RepositorioCurso.obtener`
        curso = self._con.execute("SELECT * FROM cursos WHERE clave=?", (clave,)).fetchone()
        return self._mapear(curso) if curso is not None else None

    def todos(self) -> list[Curso]:
        """Recupera todos los cursos ordenados por rowid
        y convierte cada registro en su objeto correspondiente.
        """
        # HECHO TODO E13: implementar `RepositorioCurso.todos`
        return [self._mapear(f) for f in self._con.execute("SELECT * FROM cursos ORDER BY rowid")]

    def _mapear(self, fila: sqlite3.Row) -> Curso:
        """Reconstrucción polimórfica por la columna ``tipo``.

        Utiliza Curso.crear() para instanciar el subtipo correspondiente,
        conservando la clave y los atributos almacenados.
        """
        # HECHO TODO E13: implementar `RepositorioCurso._mapear`
        return Curso.crear(fila["tipo"], fila["nombre"], fila["precio_base"], fila["atributo"], fila["clave"])


class RepositorioAlumno(Repositorio[Alumno]):
    """Persistencia de alumnos.

    Administra el almacenamiento y recuperación de los datos del alumno,
    incluyendo el nivel que tiene asociado.
    """

    def guardar(self, objeto: Alumno) -> None:
        """Inserta o actualiza los datos del alumno.

        Almacena el nombre del nivel en lugar de la instancia completa.
        """
        # HECHO TODO E13: implementar `RepositorioAlumno.guardar`
        with transaccion(self._con) as con:
            con.execute(
                "INSERT INTO alumnos VALUES (?,?,?,?) ON CONFLICT(clave) DO UPDATE SET "
                "nombre=excluded.nombre, correo=excluded.correo, nivel=excluded.nivel",
                (objeto.clave, objeto.nombre, objeto.correo, str(objeto.nivel)),
            )

    def obtener(self, clave: str) -> Alumno | None:
        """Recupera un alumno mediante su clave o devuelve None
        si no existe en la base de datos.
        """
        # HECHO TODO E13: implementar `RepositorioAlumno.obtener`
        alumno = self._con.execute("SELECT * FROM alumnos WHERE clave=?", (clave,)).fetchone()
        return self._mapear(alumno) if alumno is not None else None

    def todos(self) -> list[Alumno]:
        """Recupera todos los alumnos ordenados por rowid."""
        # HECHO TODO E13: implementar `RepositorioAlumno.todos`
        return [self._mapear(f) for f in self._con.execute("SELECT * FROM alumnos ORDER BY rowid")]

    def _mapear(self, fila: sqlite3.Row) -> Alumno:
        """Reconstruye un alumno a partir de los datos almacenados.

        Utiliza Nivel.desde_nombre() para recuperar la instancia única
        del nivel correspondiente y conserva la clave original del alumno.
        """
        # HECHO TODO E13: implementar `RepositorioAlumno._mapear`
        return Alumno(fila["nombre"], fila["correo"], Nivel.desde_nombre(fila["nivel"]), fila["clave"])


class RepositorioInscripcion(Repositorio[Inscripcion]):
    """Persistencia de inscripciones y sus líneas (composición).

    Utiliza los repositorios de cursos y alumnos para recuperar
    los objetos asociados a cada inscripción.
    """

    def __init__(
        self,
        con: sqlite3.Connection,
        repo_cursos: RepositorioCurso,
        repo_alumnos: RepositorioAlumno,
    ) -> None:
        """Inicializa la conexión y recibe los repositorios necesarios
        para reconstruir las relaciones de una inscripción.
        """
        super().__init__(con)
        self._repo_cursos = repo_cursos
        self._repo_alumnos = repo_alumnos

    def guardar(self, objeto: Inscripcion) -> None:
        """Upsert de la transacción y reemplazo de sus líneas en UNA transacción.

        Guarda la inscripción y sus líneas como una sola operación
        para mantener la consistencia de los datos.
        """
        # HECHO TODO E13: implementar `RepositorioInscripcion.guardar`
        with transaccion(self._con) as con:
            # Inserta la inscripción o actualiza su estado y alerta
            # si ya existe un registro con la misma clave.
            con.execute(
                "INSERT INTO inscripciones (clave, alumno, fecha, estado, alertada) "
                "VALUES (?, ?, ?, ?, ?) ON CONFLICT(clave) DO UPDATE SET "
                "estado=excluded.estado, alertada=excluded.alertada",
                (objeto.clave, objeto.alumno.clave, objeto.fecha.isoformat(), objeto.estado, objeto.alertada),
            )

            # Elimina las líneas anteriores para sustituirlas
            # por las que contiene actualmente la inscripción.
            con.execute("DELETE FROM lineas WHERE inscripcion=?", (objeto.clave,))

            # Guarda las líneas utilizando las claves de la inscripción
            # y del curso para mantener sus relaciones.
            con.executemany(
                "INSERT INTO lineas(inscripcion, curso, dias) VALUES (?, ?, ?)",
                [(objeto.clave, linea.curso.clave, linea.dias) for linea in objeto.lineas],
            )

    def obtener(self, clave: str) -> Inscripcion | None:
        """Recupera una inscripción mediante su clave, incluyendo
        su alumno y sus líneas, o devuelve None si no existe.
        """
        # HECHO TODO E13: implementar `RepositorioInscripcion.obtener`
        inscripcion = self._con.execute("SELECT * FROM inscripciones WHERE clave=?", (clave,)).fetchone()
        return self._mapear(inscripcion) if inscripcion is not None else None

    def todos(self) -> list[Inscripcion]:
        """Recupera todas las inscripciones ordenadas por rowid
        y reconstruye sus objetos asociados.
        """
        # HECHO TODO E13: implementar `RepositorioInscripcion.todos`
        return [self._mapear(f) for f in self._con.execute("SELECT * FROM inscripciones ORDER BY rowid")]

    def _mapear(self, fila: sqlite3.Row) -> Inscripcion:
        """Reconstruye la transacción, su alumno y sus líneas.

        Recupera los objetos asociados mediante sus repositorios,
        conservando la identidad, fecha, estado y alerta de la inscripción.
        """
        # HECHO TODO E13: implementar `RepositorioInscripcion._mapear`

        # Recupera el alumno asociado mediante su clave.
        alumno = self._repo_alumnos.obtener(fila["alumno"])

        if alumno is None:
            raise ValueError("Alumno inexistente")

        # Reconstruye la inscripción convirtiendo la fecha almacenada
        # en texto a un objeto date y la alerta a un valor booleano.
        inscripcion = Inscripcion(
            alumno, date.fromisoformat(fila["fecha"]), fila["clave"], fila["estado"], bool(fila["alertada"])
        )

        # Recupera las líneas pertenecientes a la inscripción.
        for linea in self._con.execute("SELECT * FROM lineas WHERE inscripcion=?", (inscripcion.clave,)):
            curso = self._repo_cursos.obtener(linea["curso"])

            if curso is None:
                raise ValueError("Curso inexistente")

            # Restaura la línea sin aplicar las restricciones de estado
            # correspondientes a la incorporación de nuevas líneas.
            inscripcion._restaurar_linea(curso, linea["dias"])

        return inscripcion
