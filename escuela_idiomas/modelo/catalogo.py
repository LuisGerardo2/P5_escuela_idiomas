"""E09–E10. Catálogo (agregación) y tipos anidados/locales.

Referencias: construccion05.py (``*args`` y ``**kwargs``), demo.py (el todo
referencia partes que existen por sí mismas), jerarquia13.py (clase anidada),
p10_match.py (``match``).
"""

from ..funcional.reglas import Regla, de_tipo, filtrar, precio_maximo
from .elemento import Curso


class OfertaAcademica:
    """Agregación de cursos: los contiene, pero no los crea ni los destruye.

    Administra el catálogo de cursos y permite realizar operaciones
    de búsqueda, filtrado, ordenamiento y conteo por tipo.
    """

    def __init__(self, *cursos: Curso) -> None:
        """Inicializa el catálogo permitiendo recibir uno o varios cursos."""
        # HECHO TODO E09: implementar `OfertaAcademica.__init__`

        # Se utiliza un diccionario para identificar cada curso por su clave
        # y facilitar su búsqueda.
        self.__cursos: dict[str, Curso] = {}
        self.agregar(*cursos)

    def agregar(self, *cursos: Curso) -> int:
        """Agrega uno o varios; rechaza claves repetidas. Devuelve cuántos agregó.

        Almacena referencias a cursos previamente creados,
        representando una relación de agregación.
        """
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
        """Obtiene un curso del catálogo mediante su clave.

        Raises: KeyError si no existe.
        """
        # HECHO TODO E09: implementar `OfertaAcademica.obtener`
        if clave in self.__cursos:
            return self.__cursos[clave]
        else:
            raise KeyError("No existe este curso")

    def quitar(self, clave: str) -> Curso:
        """Elimina la referencia al curso del catálogo y devuelve el objeto.

        Raises:
            KeyError: si la clave no existe en el catálogo.
        """
        # HECHO TODO E09: implementar `OfertaAcademica.quitar`
        return self.__cursos.pop(clave)

    def todos(self) -> tuple[Curso, ...]:
        """Vista inmutable en orden de inserción.

        Devuelve una tupla para evitar que se modifique directamente
        la colección de cursos desde fuera del catálogo.
        """
        # HECHO TODO E09: implementar `OfertaAcademica.todos`
        return tuple(self.__cursos.values())

    def __len__(self) -> int:
        """Devuelve el número de cursos registrados en el catálogo."""
        # HECHO TODO E09: implementar `OfertaAcademica.__len__`
        return len(self.__cursos)

    def buscar(self, **criterios: object) -> list[Curso]:
        """Filtra por ``tipo=``, ``texto=`` (en el nombre) y ``precio_max=``.

        Utiliza Regla para combinar los criterios de búsqueda mediante
        una conjunción lógica, permitiendo aplicar varios filtros
        al mismo tiempo.

        Raises:
            ValueError: criterio desconocido.
        """
        # HECHO TODO E09: implementar `OfertaAcademica.buscar`

        # Comprueba que únicamente se proporcionen criterios reconocidos.
        for criterio in criterios:
            if criterio not in ("tipo", "texto", "precio_max"):
                raise ValueError("Criterio desconocido")

        tipo = criterios.get("tipo")
        texto = criterios.get("texto")
        precio_max = criterios.get("precio_max")

        # Regla inicial que acepta todos los cursos si no se aplican filtros.
        regla = Regla(lambda c: True)

        # Combina las reglas según los criterios proporcionados.
        if isinstance(tipo, str):
            regla = regla.y(de_tipo(tipo))

        # Permite buscar coincidencias parciales en el nombre
        # sin distinguir entre mayúsculas y minúsculas.
        if isinstance(texto, str):
            regla = regla.y(Regla(lambda c: texto.lower() in c.nombre.lower()))

        if isinstance(precio_max, (int, float)):
            regla = regla.y(precio_maximo(precio_max))

        # Obtiene únicamente los cursos que cumplen todas las reglas.
        return filtrar(self.__cursos.values(), regla)

    def ordenados(self, por: str = "nombre", descendente: bool = False) -> list[Curso]:
        """Ordena por ``"nombre"``, ``"precio"`` o ``"clave"`` usando ``key=lambda``.

        Permite ordenar de manera ascendente o descendente sin modificar
        el orden original de los cursos en el catálogo.
        """
        # TODO E09: implementar `OfertaAcademica.ordenados`
        cursos = self.__cursos.values()

        # Selecciona el atributo que se utilizará como criterio de ordenamiento.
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
        """Cuenta cursos por tipo usando una CLASE LOCAL como acumulador.

        Agrupa los cursos por su prefijo y devuelve la cantidad
        registrada de cada tipo.
        """

        class Acumulador:
            """Clase local: sólo existe dentro de este método.

            Se utiliza para administrar el conteo de cursos sin definir
            una clase adicional fuera del método.
            """

            def __init__(self) -> None:
                """Inicializa el diccionario de conteos por tipo."""
                self.cuentas: dict[str, int] = {}

            def sumar(self, tipo: str) -> None:
                """Incrementa en uno el contador del tipo recibido."""
                self.cuentas[tipo] = self.cuentas.get(tipo, 0) + 1

        # HECHO TODO E10: implementar `OfertaAcademica.resumen_por_tipo`
        acumulador = Acumulador()

        # Recorre los cursos y acumula la cantidad correspondiente a cada tipo.
        for curso in self.__cursos.values():
            acumulador.sumar(curso.tipo)

        return acumulador.cuentas
