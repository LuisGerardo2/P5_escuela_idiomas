"""E07–E08 y E14. Transacción con estados, composición de líneas y totales.

Referencias: demo.py y jerarquia13.py (clase anidada), construccion13.py
(la parte la crea el todo), thread07.py (sección crítica), persistencia03.py
(pickle de objetos).
"""

import threading
from datetime import date
from typing import ClassVar
import pickle

from actor import Alumno
from clave import Clave
from contrato import Tarifable
from elemento import Curso, Presencial
from actor import Nivel
from escuela_idiomas.modelo.actor import Oro, Basico


class Inscripcion:
    """Transacción del dominio: inscripción a cursos."""

    PREFIJO: ClassVar[str] = "INS"
    ABIERTA: ClassVar[str] = "ABIERTA"
    EN_CURSO: ClassVar[str] = "EN_CURSO"
    CERRADA: ClassVar[str] = "CERRADA"
    CANCELADA: ClassVar[str] = "CANCELADA"
    #HECHO TODO E07: traducir el diagrama de estados (§6) a una tabla de transiciones
    TRANSICIONES: ClassVar[dict[str, tuple[str, ...]]] = {
        ABIERTA: (EN_CURSO, CANCELADA), EN_CURSO: (CERRADA, CANCELADA),
        CERRADA: (), CANCELADA: (),
    }

    class Linea:
        """Parte de la composición: sólo existe dentro de su transacción."""

        def __init__(self, contenedora: "Inscripcion", curso: Curso, dias: int) -> None:
            #HECHO TODO E07: implementar `Inscripcion.Linea.__init__`
            self._contenedora=contenedora
            self._curso=curso
            self._dias=dias


        @property
        def contenedora(self) -> "Inscripcion":
            """Referencia explícita al todo."""
            #HECHO TODO E07: implementar `Inscripcion.Linea.contenedora`
            return self._contenedora

        @property
        def curso(self) -> Curso:
            #HECHO TODO E07: implementar `Inscripcion.Linea.curso`
            return self._curso

        @property
        def dias(self) -> int:
            #HECHO TODO E07: implementar `Inscripcion.Linea.dias`
            return self._dias

        def importe(self) -> float:
            """Importe de la línea = cotización polimórfica del curso."""
            #HECHO TODO E08: implementar `Inscripcion.Linea.importe`
            return self.curso.cotizar(self.dias)

    def __init__(
        self,
        alumno: Alumno,
        fecha: date,
        clave: str | None = None,
        estado: str = "ABIERTA",
        alertada: bool = False,
    ) -> None:
        #HECHO TODO E07: implementar `Inscripcion.__init__`
        self._alumno = alumno
        self._fecha = fecha
        self.__clave = clave if clave is not None else Clave.siguiente(self.PREFIJO)
        Clave.registrar(self.__clave)
        self._estado = estado
        self.alertada = alertada
        self._lineas: list[Inscripcion.Linea] = []
        self._candado = threading.RLock()

    @property
    def clave(self) -> str:
        #HECHO TODO E07: implementar `Inscripcion.clave`
        return self.__clave

    @property
    def alumno(self) -> Alumno:
        #HECHO TODO E07: implementar `Inscripcion.alumno`
        return self._alumno

    @property
    def fecha(self) -> date:
        #HECHO TODO E07: implementar `Inscripcion.fecha`
        return self._fecha

    @property
    def estado(self) -> str:
        #HECHO TODO E07: implementar `Inscripcion.estado`
        return self._estado

    @property
    def lineas(self) -> tuple["Inscripcion.Linea", ...]:
        """Vista inmutable de las líneas."""
        #HECHO TODO E07: implementar `Inscripcion.lineas`
        with self._candado:
            return tuple(self._lineas)

    def agregar(self, curso: Curso, dias: int) -> "Inscripcion.Linea":
        """Crea y posee una línea; sólo en estado ABIERTA. Sección crítica."""
        #HECHO TODO E07: implementar `Inscripcion.agregar`
        with self._candado:
            if self.estado != self.ABIERTA:
                raise ValueError("Inscripción no abierta")
            linea = self.Linea(self, curso, dias)
            self._lineas.append(linea)
            return linea


    def _restaurar_linea(self, curso: Curso, dias: int) -> None:
        """Uso exclusivo de persistencia: agrega sin validar el estado."""
        #HECHO TODO E07: implementar `Inscripcion._restaurar_linea`
        with self._candado:
            self._lineas.append(self.Linea(self, curso, dias))

    def cambiar_estado(self, nuevo: str) -> None:
        """Aplica una transición válida de TRANSICIONES.

        Raises:
            ValueError: transición no permitida o EN_CURSO sin líneas.
        """
        #HECHO TODO E07: implementar `Inscripcion.cambiar_estado`
        with self._candado:
            if nuevo not in self.TRANSICIONES[self.estado] or (nuevo == self.EN_CURSO and not self._lineas):
                raise ValueError("Transición inválida")
            self._estado = nuevo

    def antiguedad(self, hoy: date) -> int:
        """Días transcurridos desde la apertura."""
        #HECHO TODO E07: implementar `Inscripcion.antiguedad`
        return (hoy - self.fecha).days

    def subtotal(self) -> float:
        """Suma de importes de las líneas."""
        #HECHO TODO E08: implementar `Inscripcion.subtotal`
        return Tarifable.redondear(sum(l.importe() for l in self.lineas))

    def descuento(self) -> float:
        """Monto de descuento según el nivel del alumno."""
        #HECHO TODO E08: implementar `Inscripcion.descuento`
        return Tarifable.redondear(self.subtotal() * self.alumno.descuento())

    def total(self) -> float:
        """Total = subtotal - descuento."""
        #HECHO TODO E08: implementar `Inscripcion.total`
        with self._candado:
            return Tarifable.redondear(self.subtotal() - self.descuento())

    def __getstate__(self) -> dict[str, object]:
        """Excluye el candado (no serializable), equivalente a ``transient``."""
        #HECHO TODO E14: implementar `Inscripcion.__getstate__`
        with self._candado:
            return {k: v for k, v in self.__dict__.items() if k != "_candado"}

    def __setstate__(self, estado: dict[str, object]) -> None:
        """Restaura atributos y crea un candado nuevo."""
        #HECHO TODO E14: implementar `Inscripcion.__setstate__`
        self.__dict__.update(estado)
        self._candado = threading.RLock()


    def __str__(self) -> str:
        #HECHO TODO E07: implementar `Inscripcion.__str__`
        return f"{self.clave} {self.estado} {self.total():.2f}"


alumno = Alumno("Luis", "vargas@gmail.com", Oro())

curso1 = Presencial("Hola", 90, 6)
curso2 = Presencial("Hola", 90, 6)

inscripcion = Inscripcion(alumno, date(2026,12,1), None, estado="ABIERTA")



inscripcion.agregar(curso1,2)
inscripcion.agregar(curso2,3)
print(inscripcion)

print(len(inscripcion.lineas))

for linea in inscripcion.lineas:
    print(linea.curso,linea.dias, linea.importe())

print(inscripcion.antiguedad(date(2026, 12, 3)))


#print(inscripcion.estado)
#print(inscripcion.cambiar_estado(Inscripcion.EN_CURSO))
#print(inscripcion.estado)

# Serializar
datos = pickle.dumps(inscripcion)

# Deserializar
recuperada = pickle.loads(datos)

print(recuperada)
print(recuperada.estado)
print(len(recuperada.lineas))
print(recuperada.total())




