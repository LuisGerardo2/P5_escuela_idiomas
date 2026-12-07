"""E02. Contrato raíz del dominio Escuela de idiomas.

Abstracción (Booch): define QUÉ se puede pedir a todo objeto cotizable,
sin decir CÓMO. Referencias: jerarquia06.py (ABC y @abstractmethod),
construccion09.py (@classmethod y @staticmethod), construccion01.py
(atributos de clase).
"""

from abc import ABC, abstractmethod
from typing import ClassVar


class Tarifable(ABC):
    """Contrato raíz: todo lo que puede cotizarse por un número de días."""

    # Moneda utilizada para las cotizaciones.
    MONEDA: ClassVar[str] = "MXN"

    # Porcentaje de IVA aplicado a las cotizaciones.
    IVA: ClassVar[float] = 0.16

    def cotizar(self, dias: int) -> float:
        """Método plantilla: valida ``dias`` y delega en ``_calcular``.

        Permite establecer una validación común sin conocer la forma
        en que cada objeto calcula su tarifa.

        Raises:
            ValueError: si ``dias`` es menor que 1.
        """
        # HECHO TODO E02: implementar `Tarifable.cotizar`
        if dias < 1:
            raise ValueError("Los dias deben ser mayores o iguales a uno")
        return self._calcular(dias)

    def cotizar_con_iva(self, dias: int) -> float:
        """Cotización con IVA, redondeada a dos decimales.

        Reutiliza el método cotizar para obtener el importe
        y posteriormente aplicarle el IVA.
        """
        # HECHO TODO E02: implementar `Tarifable.cotizar_con_iva`
        return self.redondear(self.cotizar(dias) * (1 + self.IVA))

    @abstractmethod
    def _calcular(self, dias: int) -> float:
        """Paso variable del método plantilla (lo define cada subtipo).

        Obliga a las subclases concretas a proporcionar una implementación
        para el cálculo de la tarifa.
        """

    @staticmethod
    def redondear(valor: float) -> float:
        """Redondea a dos decimales (no depende de la instancia).

        Centraliza el redondeo de los importes para mantener
        un criterio común en todo el dominio.
        """
        # HECHO TODO E02: implementar `Tarifable.redondear`
        return round(valor, 2)

    @classmethod
    def moneda(cls) -> str:
        """Devuelve la moneda declarada en la clase (construccion09bis.py).

        Permite consultar la moneda sin necesidad de crear una instancia.
        """
        # HECHO TODO E02: implementar `Tarifable.moneda`
        return cls.MONEDA
