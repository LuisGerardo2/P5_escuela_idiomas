"""Consumo de eventos en el hilo de Tkinter mediante after()."""

import tkinter as tk
from collections.abc import Callable
from datetime import datetime
from tkinter import ttk

from ..app.controlador import Controlador
from .componentes import ejecutar


class VistaEventos(ttk.Frame):
    """Bitácora visual y revisión manual mediante el controlador.

    Presenta los eventos generados por el sistema y permite solicitar
    una revisión manual de las inscripciones.
    """

    def __init__(self, padre: tk.Misc, controlador: Controlador, actualizar: Callable[[], None]) -> None:
        """Inicializa la bitácora de eventos y el botón de revisión manual."""
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.actualizar = actualizar

        ttk.Label(self, text="Eventos del monitor y operaciones del sistema").pack(anchor="w")

        # Lista utilizada para mostrar los eventos recibidos.
        self.lista = tk.Listbox(self, font=("TkFixedFont", 11))
        self.lista.pack(fill="both", expand=True, pady=10)

        # Permite ejecutar las reglas del monitor de manera manual.
        ttk.Button(self, text="Revisar ahora", command=self._revisar).pack(anchor="w")

    def _revisar(self) -> None:
        """Solicita revisión manual; no reproduce las reglas del monitor."""

        def accion() -> str:
            """Solicita la revisión al controlador y prepara un mensaje
            con las cancelaciones y alertas generadas.
            """
            canceladas, alertas = self.controlador.revisar()

            # Cuenta las inscripciones canceladas, incluyendo
            # las cancelaciones anteriores a la revisión actual.
            total = sum(f["estado"] == "CANCELADA" for f in self.controlador.inscripciones())

            return (
                f"Nuevas cancelaciones automáticas: {canceladas}; alertas nuevas: {alertas}\n"
                f"Total de inscripciones canceladas: {total}"
            )

        # Delega el manejo de errores, la presentación del resultado
        # y la actualización de la interfaz.
        ejecutar(self, accion, self.actualizar)

    def recibir(self, eventos: list[str]) -> None:
        """Añade eventos ya extraídos de la cola desde el hilo gráfico.

        Registra cada evento acompañado de la hora en que se presenta
        y desplaza la lista hasta el último elemento.
        """
        for evento in eventos:
            self.lista.insert("end", f"{datetime.now():%H:%M:%S}  {evento}")

        # Mantiene visibles los eventos más recientes.
        self.lista.see("end")
