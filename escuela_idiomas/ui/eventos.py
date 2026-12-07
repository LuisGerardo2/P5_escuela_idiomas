"""Consumo de eventos en el hilo de Tkinter mediante after()."""

import tkinter as tk
from collections.abc import Callable
from datetime import datetime
from tkinter import ttk

from ..app.controlador import Controlador
from .componentes import ejecutar


class VistaEventos(ttk.Frame):
    """Bitácora visual y revisión manual mediante el controlador."""

    def __init__(self, padre: tk.Misc, controlador: Controlador, actualizar: Callable[[], None]) -> None:
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.actualizar = actualizar
        ttk.Label(self, text="Eventos del monitor y operaciones del sistema").pack(anchor="w")
        self.lista = tk.Listbox(self, font=("TkFixedFont", 11))
        self.lista.pack(fill="both", expand=True, pady=10)
        ttk.Button(self, text="Revisar ahora", command=self._revisar).pack(anchor="w")

    def _revisar(self) -> None:
        """Solicita revisión manual; no reproduce las reglas del monitor."""

        def accion() -> str:
            canceladas, alertas = self.controlador.revisar()
            total = sum(f["estado"] == "CANCELADA" for f in self.controlador.inscripciones())
            return (
                f"Nuevas cancelaciones automáticas: {canceladas}; alertas nuevas: {alertas}\n"
                f"Total de inscripciones canceladas: {total}"
            )

        ejecutar(self, accion, self.actualizar)

    def recibir(self, eventos: list[str]) -> None:
        """Añade eventos ya extraídos de la cola desde el hilo gráfico."""
        for evento in eventos:
            self.lista.insert("end", f"{datetime.now():%H:%M:%S}  {evento}")
        self.lista.see("end")
