"""E12. Tarea periódica con detención cooperativa.

Referencias: thread07.py (subclase de ``threading.Thread`` con ``run``),
thread04.py (``threading.Event``), thread01.py (``join``).
"""

import threading
from abc import ABC, abstractmethod


class TareaPeriodica(threading.Thread, ABC):
    """Hilo que ejecuta ``ejecutar()`` cada ``periodo`` segundos hasta ``detener()``.

    Define el comportamiento común de una tarea periódica, delegando
    en las subclases el trabajo que se realizará en cada ciclo.
    """

    def __init__(self, periodo: float, nombre: str = "tarea") -> None:
        """Inicializa el hilo, el periodo de espera y los mecanismos
        necesarios para controlar su ejecución y detención.
        """
        # HECHO TODO E12: implementar `TareaPeriodica.__init__`

        # Se configura como daemon para que no impida la salida del programa.
        super().__init__(name=nombre, daemon=True)

        # Tiempo de espera entre ejecuciones.
        self._periodo = periodo
        self._nombre = nombre

        # Evento utilizado para solicitar la detención cooperativa del hilo.
        self._alto = threading.Event()

        # Contador de ejecuciones completadas.
        self.ejecuciones = 0

    def run(self) -> None:
        """Ciclo: mientras el evento no esté activo, ejecutar y esperar.

        Se ejecuta automáticamente al iniciar el hilo mediante start().
        """
        # HECHO TODO E12: implementar `TareaPeriodica.run`
        while not self._alto.is_set():
            self.ejecutar()
            self.ejecuciones += 1

            # Espera durante el periodo establecido o hasta que se
            # solicite la detención del hilo.
            self._alto.wait(self._periodo)

    def detener(self, espera: float = 2.0) -> None:
        """Detención cooperativa: activa el evento y espera con ``join``.

        Solicita la finalización del hilo sin interrumpir forzosamente
        el trabajo que esté realizando.
        """
        # HECHO TODO E12: implementar `TareaPeriodica.detener`
        self._alto.set()

        # Si el hilo continúa activo, espera hasta el tiempo establecido
        # para permitir que termine su ejecución.
        if self.is_alive():
            self.join(espera)

    @abstractmethod
    def ejecutar(self) -> None:
        """Trabajo de cada ciclo.

        Cada subclase debe implementar la actividad que realizará
        periódicamente, sin redefinir el mecanismo de ejecución del hilo.
        """
