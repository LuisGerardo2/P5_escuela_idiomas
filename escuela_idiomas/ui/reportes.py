"""Presentación gráfica de los cuatro reportes calculados por el servicio."""

import ast
import tkinter as tk
from tkinter import ttk

from ..app.controlador import Controlador
from .graficas import GraficaAnillo, GraficaBarras


class VistaReportes(ttk.Frame):
    """Interpreta los textos del controlador sin recalcular estadísticas."""

    def __init__(self, padre: tk.Misc, controlador: Controlador) -> None:
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.contenido = ttk.Frame(self)
        self.contenido.pack(fill="both", expand=True)
        for i in range(2):
            self.contenido.columnconfigure(i, weight=1, uniform="reportes")
            self.contenido.rowconfigure(i, weight=1, uniform="reportes")

    def refrescar(self) -> None:
        """Reconstruye gráficas y el indicador monetario de ticket promedio."""
        for widget in self.contenido.winfo_children():
            widget.destroy()
        for i, (nombre, valor) in enumerate(self.controlador.reportes().items()):
            tarjeta = ttk.LabelFrame(self.contenido, text=nombre, padding=10)
            tarjeta.grid(row=i // 2, column=i % 2, sticky="nsew", padx=5, pady=5)
            if nombre == "Ticket promedio":
                ttk.Label(tarjeta, text=f"${float(valor):,.2f}", font=("Segoe UI", 26, "bold")).pack(
                    expand=True
                )
                ttk.Label(tarjeta, text="Inscripciones cerradas").pack()
                continue
            # literal_eval interpreta únicamente literales, no ejecuta código.
            datos = ast.literal_eval(valor)
            pares = datos.items() if isinstance(datos, dict) else datos
            if nombre == "Conteo por estado":
                GraficaAnillo(tarjeta, [(str(k), float(v)) for k, v in pares]).pack(fill="both", expand=True)
                continue
            GraficaBarras(
                tarjeta, [(str(k), float(v)) for k, v in pares], "$" if nombre == "Ingresos por tipo" else ""
            ).pack(fill="both", expand=True)
