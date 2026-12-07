"""E09–E10. Catálogo (agregación) y tipos anidados/locales.

Referencias: construccion05.py (``*args`` y ``**kwargs``), demo.py (el todo
referencia partes que existen por sí mismas), jerarquia13.py (clase anidada),
p10_match.py (``match``).
"""

from .elemento import Curso
from ..funcional.reglas import Regla, de_tipo, precio_maximo


class OfertaAcademica:
    """Agregación de cursos: los contiene, pero no los crea ni los destruye."""

    def __init__(self, *cursos: Curso) -> None:
        # HECHO TODO E09: implementar `OfertaAcademica.__init__
        self.__cursos: dict[str, Curso] = {}
        self.agregar(*cursos)

    def agregar(self, *cursos: Curso) -> int:
        """Agrega uno o varios; rechaza claves repetidas. Devuelve cuántos agregó."""
        # HECHO TODO E09: implementar `OfertaAcademica.agregar`
        contador = 0

        for curso in cursos:
            if curso.clave not in self.__cursos:
                self.__cursos[curso.clave] = curso
                contador += 1
            else:
                raise ValueError("El curso ya existe")

        return contador

    def obtener(self, clave: str) -> Curso:
        """Raises: KeyError si no existe."""
        # HECHO TODO E09: implementar `OfertaAcademica.obtener`
        if clave in self.__cursos:
            return self.__cursos[clave]
        else:
            raise KeyError("No existe este curso")

    def quitar(self, clave: str) -> Curso:
        # HECHO TODO E09: implementar `OfertaAcademica.quitar`
        return self.__cursos.pop(clave)

    def todos(self) -> tuple[Curso, ...]:
        """Vista inmutable en orden de inserción."""
        # HECHO TODO E09: implementar `OfertaAcademica.todos`
        return tuple(self.__cursos.values())

    def __len__(self) -> int:
        # HECHO TODO E09: implementar `OfertaAcademica.__len__`
        return len(self.__cursos)

    def buscar(self, **criterios: object) -> list[Curso]:
        """Filtra por ``tipo=``, ``texto=`` (en el nombre) y ``precio_max=``.

        Raises:
            ValueError: criterio desconocido.
        """
        # HECHO TODO E09: implementar `OfertaAcademica.buscar`
        for criterio in criterios:
            if criterio not in ("tipo", "texto", "precio_max"):
                raise ValueError("Criterio desconocido")

        tipo = criterios.get("tipo")
        texto = criterios.get("texto")
        precio_max = criterios.get("precio_max")

        regla = Regla(lambda c: True)

        if isinstance(tipo, str):
            regla = regla.y(de_tipo(tipo))

        if isinstance(texto, str):
            regla = regla.y(
                Regla(lambda c: texto.lower() in c.nombre.lower())
            )

        if isinstance(precio_max, (int, float)):
            regla = regla.y(precio_maximo(precio_max))

        return list(filter(regla, self.__cursos.values()))

    def ordenados(self, por: str = "nombre", descendente: bool = False) -> list[Curso]:
        """Ordena por ``"nombre"``, ``"precio"`` o ``"clave"`` usando ``key=lambda``."""
        # TODO E09: implementar `OfertaAcademica.ordenados`
        cursos = self.__cursos.values()

        match por:
            case "nombre":
                return sorted(cursos, key=lambda c: c.nombre, reverse=descendente)
            case "precio":
                return sorted(cursos, key=lambda c: c.precio_base, reverse=descendente)
            case "clave":
                return sorted(cursos, key=lambda c: c.clave, reverse=descendente)
            case _:
                raise ValueError("Orden inválido")

    def resumen_por_tipo(self) -> dict[str, int]:
        """Cuenta cursos por tipo usando una CLASE LOCAL como acumulador."""

        class Acumulador:
            """Clase local: sólo existe dentro de este método."""

            def __init__(self) -> None:
                self.cuentas: dict[str, int] = {}

            def sumar(self, tipo: str) -> None:
                self.cuentas[tipo] = self.cuentas.get(tipo, 0) + 1

        # HECHO TODO E10: implementar `OfertaAcademica.resumen_por_tipo`
        acumulador = Acumulador()

        for curso in self.__cursos.values():
            acumulador.sumar(curso.tipo)

        return acumulador.cuentas
