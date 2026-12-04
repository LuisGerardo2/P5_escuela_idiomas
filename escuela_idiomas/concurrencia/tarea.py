"""E12. Tarea periódica con detención cooperativa.

Referencias: thread07.py (subclase de ``threading.Thread`` con ``run``),
thread04.py (``threading.Event``), thread01.py (``join``).
"""

import threading
from abc import ABC, abstractmethod


class TareaPeriodica(threading.Thread, ABC):
    """Hilo que ejecuta ``ejecutar()`` cada ``periodo`` segundos hasta ``detener()``."""

    def __init__(self, periodo: float, nombre: str = "tarea") -> None:
        #HECHO TODO E12: implementar `TareaPeriodica.__init__`
        self._periodo=periodo
        self._nombre=nombre
        self._alto=threading.Even()


    def run(self) -> None:
        """Ciclo: mientras el evento no esté activo, ejecutar y esperar."""
        #HECHO TODO E12: implementar `TareaPeriodica.run`
        while not self._alto.is_set():
            self.ejecutar()
            self._alto.wait(self.periodo)

    def detener(self, espera: float = 2.0) -> None:
        """Detención cooperativa: activa el evento y espera con ``join``."""
        #HECHO TODO E12: implementar `TareaPeriodica.detener`
        self._alto.set()
        if self.is_alive():
            self.join(espera)

    @abstractmethod
    def ejecutar(self) -> None:
        """Trabajo de cada ciclo."""
