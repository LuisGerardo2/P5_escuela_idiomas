"""E11. Programación funcional: reglas invocables y combinables.

Referencias: construccion15.py (objetos invocables con ``__call__``),
jerarquia10b.py (funciones como valores), uso de ``lambda`` en los ejemplos.
"""

from collections.abc import Callable, Iterable

from ..modelo.elemento import Curso

Predicado = Callable[[Curso], bool]


class Regla:
    """Predicado con nombre; se usa como función: ``regla(curso)``."""

    def __init__(self, predicado: Predicado, nombre: str = "regla") -> None:
        self._predicado = predicado
        self.nombre = nombre

    def __call__(self, curso: Curso) -> bool:
        """Evalúa la regla (construccion15.py)."""
        # HECHO TODO E11: implementar `Regla.__call__`
        return self._predicado(curso)

    def y(self, otra: "Regla") -> "Regla":
        """Conjunción: nueva regla con lambda que captura self y otra."""
        # HECHO TODO E11: implementar `Regla.y`
        return Regla(lambda c: self(c) and otra(c))

    def o(self, otra: "Regla") -> "Regla":
        """Disyunción."""
        # HECHO TODO E11: implementar `Regla.o`
        return Regla(lambda c: self(c) or otra(c))

    def negar(self) -> "Regla":
        """Negación."""
        # HECHO TODO E11: implementar `Regla.negar`
        return Regla(lambda c: not self(c))

    def __str__(self) -> str:
        return self.nombre


def precio_maximo(limite: float) -> Regla:
    """Fábrica de reglas: la lambda captura ``limite``."""
    # HECHO TODO E11: implementar `precio_maximo`
    return Regla(lambda c: c.precio_base <= limite)


def de_tipo(prefijo: str) -> Regla:
    """Fábrica de reglas por prefijo de subtipo."""
    # HECHO TODO E11: implementar `de_tipo`
    return Regla(lambda c: c.tipo == prefijo)


def filtrar(cursos: Iterable[Curso], regla: Callable[[Curso], bool]) -> list[Curso]:
    """Función de orden superior: recibe la regla como argumento."""
    # HECHO TODO E11: implementar `filtrar`
    return [c for c in cursos if regla(c)]


def aplicar(cursos: Iterable[Curso], funcion: Callable[[Curso], float]) -> list[float]:
    """Función de orden superior: transforma cada curso con ``funcion``."""
    # HECHO TODO E11: implementar `aplicar`
    return [funcion(c) for c in cursos]
