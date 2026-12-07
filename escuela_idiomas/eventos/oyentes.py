"""E15. Oyentes de eventos (Observer) para desacoplar servicio y UI.

Referencias: jerarquia07.py (interfaz común vía ABC). ``queue.Queue`` es la
única biblioteca adicional (estándar) para pasar eventos entre hilos.
"""

import queue
from abc import ABC, abstractmethod


class Oyente(ABC):
    """Interfaz de quien desea ser notificado.

    Define un contrato común para los oyentes, permitiendo que el servicio
    notifique eventos sin conocer su implementación concreta.
    """

    @abstractmethod
    def notificar(self, evento: str, detalle: str) -> None:
        """Recibe un evento (``ALTA``, ``ESTADO``, ``CANCELACION``, ``ALERTA``...).

        Cada oyente debe definir cómo procesa o almacena
        el evento y su detalle.
        """


class OyenteMemoria(Oyente):
    """Guarda los eventos en una lista (pruebas y bitácora)."""

    def __init__(self) -> None:
        """Inicializa la lista donde se almacenarán los eventos recibidos."""
        self.eventos: list[tuple[str, str]] = []

    def notificar(self, evento: str, detalle: str) -> None:
        """Almacena el evento y su detalle como una tupla,
        conservando el orden en que fueron recibidos.
        """
        # HECHO TODO E15: implementar `OyenteMemoria.notificar`
        self.eventos.append((evento, detalle))


class OyenteCola(Oyente):
    """Deposita eventos en una cola segura; el hilo de la UI la vacía.

    Permite comunicar los eventos del servicio y del monitor a la
    interfaz gráfica sin manipular directamente sus componentes
    desde otro hilo.
    """

    def __init__(self) -> None:
        """Inicializa una cola segura para la comunicación entre hilos."""
        self.cola: queue.Queue[tuple[str, str]] = queue.Queue()

    def notificar(self, evento: str, detalle: str) -> None:
        """Deposita el evento y su detalle en la cola para que
        posteriormente sean procesados por el hilo de la UI.
        """
        # HECHO TODO E15: implementar `OyenteCola.notificar`
        self.cola.put((evento, detalle))

    def pendientes(self) -> list[tuple[str, str]]:
        """Extrae sin bloquear todos los eventos pendientes.

        Devuelve los eventos en orden de llegada y los retira
        de la cola para evitar que se procesen nuevamente.
        """
        # HECHO TODO E15: implementar `OyenteCola.pendientes`
        resultado: list[tuple[str, str]] = []

        while True:
            try:
                # Extrae el siguiente evento sin esperar si la cola está vacía.
                resultado.append(self.cola.get_nowait())
            except queue.Empty:
                # Finaliza cuando no quedan eventos pendientes.
                return resultado
