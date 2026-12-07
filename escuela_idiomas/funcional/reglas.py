"""E11. Programación funcional: reglas invocables y combinables.

Referencias: construccion15.py (objetos invocables con ``__call__``),
jerarquia10b.py (funciones como valores), uso de ``lambda`` en los ejemplos.
"""

from collections.abc import Callable, Iterable

from ..modelo.elemento import Curso

# Alias de tipo que representa una función que recibe un curso
# y devuelve un valor booleano.
Predicado = Callable[[Curso], bool]


class Regla:
    """Predicado con nombre; se usa como función: ``regla(curso)``.

    Encapsula una condición que puede evaluarse sobre un curso
    y combinarse con otras reglas mediante operadores lógicos.
    """

    def __init__(self, predicado: Predicado, nombre: str = "regla") -> None:
        """Inicializa la regla almacenando la función que se evaluará
        y el nombre que la identifica.
        """
        self._predicado = predicado
        self.nombre = nombre

    def __call__(self, curso: Curso) -> bool:
        """Evalúa la regla (construccion15.py).

        Permite utilizar una instancia de Regla como una función,
        devolviendo True si el curso cumple la condición.
        """
        # HECHO TODO E11: implementar `Regla.__call__`
        return self._predicado(curso)

    def y(self, otra: "Regla") -> "Regla":
        """Conjunción: nueva regla con lambda que captura self y otra.

        La nueva regla se cumple únicamente cuando ambas condiciones
        son verdaderas, sin modificar las reglas originales.
        """
        # HECHO TODO E11: implementar `Regla.y`
        return Regla(lambda c: self(c) and otra(c))

    def o(self, otra: "Regla") -> "Regla":
        """Disyunción.

        Genera una nueva regla que se cumple cuando al menos una
        de las dos condiciones es verdadera.
        """
        # HECHO TODO E11: implementar `Regla.o`
        return Regla(lambda c: self(c) or otra(c))

    def negar(self) -> "Regla":
        """Negación.

        Genera una nueva regla que invierte el resultado
        de la condición original.
        """
        # HECHO TODO E11: implementar `Regla.negar`
        return Regla(lambda c: not self(c))

    def __str__(self) -> str:
        """Devuelve el nombre como representación textual de la regla."""
        return self.nombre


def precio_maximo(limite: float) -> Regla:
    """Fábrica de reglas: la lambda captura ``limite``.

    Crea una regla que acepta los cursos cuyo precio base
    sea menor o igual al límite proporcionado.
    """
    # HECHO TODO E11: implementar `precio_maximo`
    return Regla(lambda c: c.precio_base <= limite)


def de_tipo(prefijo: str) -> Regla:
    """Fábrica de reglas por prefijo de subtipo.

    Crea una regla que acepta únicamente los cursos
    cuyo tipo coincide con el prefijo proporcionado.
    """
    # HECHO TODO E11: implementar `de_tipo`
    return Regla(lambda c: c.tipo == prefijo)


def filtrar(cursos: Iterable[Curso], regla: Callable[[Curso], bool]) -> list[Curso]:
    """Función de orden superior: recibe la regla como argumento.

    Recorre una colección de cursos y devuelve una lista
    con aquellos que cumplen la condición proporcionada.
    """
    # HECHO TODO E11: implementar `filtrar`
    return [c for c in cursos if regla(c)]


def aplicar(cursos: Iterable[Curso], funcion: Callable[[Curso], float]) -> list[float]:
    """Función de orden superior: transforma cada curso con ``funcion``.

    Aplica la función recibida a cada curso y devuelve una lista
    con los resultados numéricos obtenidos.
    """
    # HECHO TODO E11: implementar `aplicar`
    return [funcion(c) for c in cursos]
