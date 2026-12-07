"""E07–E08 y E14. Transacción con estados, composición de líneas y totales.

Referencias: demo.py y jerarquia13.py (clase anidada), construccion13.py
(la parte la crea el todo), thread07.py (sección crítica), persistencia03.py
(pickle de objetos).
"""

import threading
from datetime import date
from typing import ClassVar

from .actor import Alumno
from .clave import Clave
from .contrato import Tarifable
from .elemento import Curso


class Inscripcion:
    """Transacción del dominio: inscripción a cursos.

    Administra los cursos inscritos por un alumno, controla los cambios
    de estado y calcula los importes correspondientes a la inscripción.
    """

    # Prefijo utilizado para identificar las inscripciones.
    PREFIJO: ClassVar[str] = "INS"

    # Estados en los que puede encontrarse una inscripción.
    ABIERTA: ClassVar[str] = "ABIERTA"
    EN_CURSO: ClassVar[str] = "EN_CURSO"
    CERRADA: ClassVar[str] = "CERRADA"
    CANCELADA: ClassVar[str] = "CANCELADA"

    # HECHO TODO E07: traducir el diagrama de estados (§6) a una tabla de transiciones

    # Define los estados a los que se puede pasar desde cada estado.
    # CERRADA y CANCELADA son estados finales, no permiten transiciones.
    TRANSICIONES: ClassVar[dict[str, tuple[str, ...]]] = {
        ABIERTA: (EN_CURSO, CANCELADA),
        EN_CURSO: (CERRADA, CANCELADA),
        CERRADA: (),
        CANCELADA: (),
    }

    class Linea:
        """Parte de la composición: sólo existe dentro de su transacción.

        Representa un curso inscrito y el número de días por los
        que se contrata. Su creación es responsabilidad de Inscripcion.
        """

        def __init__(self, contenedora: "Inscripcion", curso: Curso, dias: int) -> None:
            """Inicializa la línea y establece su relación con la inscripción.

            Valida que el número de días corresponda a un entero entre 1 y 7.
            """
            # HECHO TODO E07: implementar `Inscripcion.Linea.__init__`
            if not Curso._es_convertible(dias, int) or float(dias) != int(dias) or not 1 <= int(dias) <= 7:
                raise ValueError("Los días deben ser enteros entre 1 y 7.")
            self._contenedora = contenedora
            self._curso = curso
            self._dias = int(dias)

        @property
        def contenedora(self) -> "Inscripcion":
            """Referencia explícita al todo.

            Permite conocer la inscripción a la que pertenece la línea.
            """
            # HECHO TODO E07: implementar `Inscripcion.Linea.contenedora`
            return self._contenedora

        @property
        def curso(self) -> Curso:
            """Devuelve el curso asociado a la línea."""
            # HECHO TODO E07: implementar `Inscripcion.Linea.curso`
            return self._curso

        @property
        def dias(self) -> int:
            """Devuelve el número de días contratados para el curso."""
            # HECHO TODO E07: implementar `Inscripcion.Linea.dias`
            return self._dias

        def importe(self) -> float:
            """Importe de la línea = cotización polimórfica del curso.

            Delega el cálculo al curso sin necesidad de conocer su subtipo.
            """
            # HECHO TODO E08: implementar `Inscripcion.Linea.importe`
            return self.curso.cotizar(self.dias)

    def __init__(
        self,
        alumno: Alumno,
        fecha: date,
        clave: str | None = None,
        estado: str = "ABIERTA",
        alertada: bool = False,
    ) -> None:
        """Inicializa una inscripción nueva o recuperada de la persistencia.

        Por defecto se crea en estado ABIERTA, sin líneas y sin
        alertas previas.
        """
        # HECHO TODO E07: implementar `Inscripcion.__init__`
        self._alumno = alumno
        self._fecha = fecha

        # Genera una clave nueva o conserva la proporcionada.
        self.__clave = clave if clave is not None else Clave.siguiente(self.PREFIJO)
        Clave.registrar(self.__clave)

        self._estado = estado

        # Indica si el monitor ya generó una alerta para esta inscripción.
        self.alertada = alertada

        # Almacena las líneas que forman parte de la inscripción.
        self._lineas: list[Inscripcion.Linea] = []

        # Se utiliza un candado reentrante porque existen métodos
        # que adquieren el mismo candado mediante llamadas anidadas,
        # evitando que el hilo se bloquee a sí mismo.
        self._candado = threading.RLock()

    @property
    def clave(self) -> str:
        """Identidad de la inscripción, de solo lectura."""
        # HECHO TODO E07: implementar `Inscripcion.clave`
        return self.__clave

    @property
    def alumno(self) -> Alumno:
        """Devuelve el alumno al que pertenece la inscripción."""
        # HECHO TODO E07: implementar `Inscripcion.alumno`
        return self._alumno

    @property
    def fecha(self) -> date:
        """Devuelve la fecha de apertura de la inscripción."""
        # HECHO TODO E07: implementar `Inscripcion.fecha`
        return self._fecha

    @property
    def estado(self) -> str:
        """Devuelve el estado actual de la inscripción.

        No cuenta con setter para que los cambios de estado se realicen
        mediante cambiar_estado y respeten las transiciones permitidas.
        """
        # HECHO TODO E07: implementar `Inscripcion.estado`
        return self._estado

    @property
    def lineas(self) -> tuple["Inscripcion.Linea", ...]:
        """Vista inmutable de las líneas.

        Devuelve una tupla para evitar que se modifique directamente
        la colección de líneas desde fuera de la inscripción.
        """
        # HECHO TODO E07: implementar `Inscripcion.lineas`
        with self._candado:
            return tuple(self._lineas)

    def agregar(self, curso: Curso, dias: int) -> "Inscripcion.Linea":
        """Crea y posee una línea; sólo en estado ABIERTA. Sección crítica.

        Valida el estado de la inscripción y evita registrar un mismo
        curso más de una vez antes de crear la línea.
        """
        # HECHO TODO E07: implementar `Inscripcion.agregar`
        with self._candado:
            if self.estado != self.ABIERTA:
                raise ValueError("Inscripción no abierta")

            # Compara las claves para identificar cursos repetidos.
            if any(linea.curso.clave == curso.clave for linea in self._lineas):
                raise ValueError("El curso ya está registrado en esta inscripción.")

            # La inscripción crea y almacena sus propias líneas,
            # representando la relación de composición.
            linea = self.Linea(self, curso, dias)
            self._lineas.append(linea)
            return linea

    def _restaurar_linea(self, curso: Curso, dias: int) -> None:
        """Uso exclusivo de persistencia: agrega sin validar el estado.

        Permite reconstruir las líneas de una inscripción existente,
        incluso cuando su estado ya no permite agregar nuevos cursos.
        """
        # HECHO TODO E07: implementar `Inscripcion._restaurar_linea`
        with self._candado:
            self._lineas.append(self.Linea(self, curso, dias))

    def cambiar_estado(self, nuevo: str) -> None:
        """Aplica una transición válida de TRANSICIONES.

        Centraliza los cambios de estado para garantizar que se
        respeten las reglas establecidas en el diagrama de estados.

        Raises:
            ValueError: transición no permitida o EN_CURSO sin líneas.
        """
        # HECHO TODO E07: implementar `Inscripcion.cambiar_estado`
        with self._candado:
            if nuevo not in self.TRANSICIONES[self.estado] or (nuevo == self.EN_CURSO and not self._lineas):
                raise ValueError("Transición inválida")
            self._estado = nuevo

    def antiguedad(self, hoy: date) -> int:
        """Días transcurridos desde la apertura.

        Recibe la fecha actual como parámetro para no depender
        directamente del reloj del sistema y facilitar las pruebas.
        """
        # HECHO TODO E07: implementar `Inscripcion.antiguedad`
        return (hoy - self.fecha).days

    def subtotal(self) -> float:
        """Suma de importes de las líneas.

        Obtiene el importe de cada línea y redondea la suma
        a dos decimales antes de aplicar el descuento.
        """
        # HECHO TODO E08: implementar `Inscripcion.subtotal`
        return Tarifable.redondear(sum(linea.importe() for linea in self.lineas))

    def descuento(self) -> float:
        """Monto de descuento según el nivel del alumno.

        Aplica al subtotal el porcentaje de descuento obtenido
        mediante el alumno, sin conocer directamente su nivel.
        """
        # HECHO TODO E08: implementar `Inscripcion.descuento`
        return Tarifable.redondear(self.subtotal() * self.alumno.descuento())

    def total(self) -> float:
        """Total = subtotal - descuento.

        Protege el cálculo para evitar que se agreguen líneas
        mientras se obtiene el importe final.
        """
        # HECHO TODO E08: implementar `Inscripcion.total`
        with self._candado:
            return Tarifable.redondear(self.subtotal() - self.descuento())

    def __getstate__(self) -> dict[str, object]:
        """Excluye el candado (no serializable), equivalente a ``transient``.

        Devuelve los atributos que se conservarán al serializar
        la inscripción mediante pickle.
        """
        # HECHO TODO E14: implementar `Inscripcion.__getstate__`
        with self._candado:
            return {k: v for k, v in self.__dict__.items() if k != "_candado"}

    def __setstate__(self, estado: dict[str, object]) -> None:
        """Restaura atributos y crea un candado nuevo.

        Recupera los atributos de la inscripción deserializada
        y restablece el mecanismo de sincronización.
        """
        # HECHO TODO E14: implementar `Inscripcion.__setstate__`
        self.__dict__.update(estado)
        self._candado = threading.RLock()

    def __str__(self) -> str:
        """Representación textual de la inscripción con su clave, estado y total."""
        # HECHO TODO E07: implementar `Inscripcion.__str__`
        return f"{self.clave} {self.estado} {self.total():.2f}"
