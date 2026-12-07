"""Presentación gráfica de los cuatro reportes calculados por el servicio."""

import ast
import tkinter as tk
from tkinter import ttk

from ..app.controlador import Controlador
from .graficas import GraficaAnillo, GraficaBarras


class VistaReportes(ttk.Frame):
    """Interpreta los textos del controlador sin recalcular estadísticas.

    Presenta los resultados mediante gráficas reutilizables
    e indicadores monetarios.
    """

    def __init__(self, padre: tk.Misc, controlador: Controlador) -> None:
        """Inicializa el contenedor donde se presentan los cuatro reportes."""
        super().__init__(padre, padding=16)
        self.controlador = controlador

        # Crea el contenedor de los reportes.
        self.contenido = ttk.Frame(self)
        self.contenido.pack(fill="both", expand=True)

        # Configura una distribución de dos filas y dos columnas
        # que se ajustan uniformemente al tamaño de la ventana.
        for i in range(2):
            self.contenido.columnconfigure(i, weight=1, uniform="reportes")
            self.contenido.rowconfigure(i, weight=1, uniform="reportes")

    def refrescar(self) -> None:
        """Reconstruye gráficas y el indicador monetario de ticket promedio.

        Recupera los reportes actualizados mediante el controlador
        y selecciona la representación gráfica correspondiente.
        """

        # Elimina los componentes anteriores para evitar duplicar los reportes.
        for widget in self.contenido.winfo_children():
            widget.destroy()

        for i, (nombre, valor) in enumerate(self.controlador.reportes().items()):
            # Crea un contenedor independiente para cada reporte.
            tarjeta = ttk.LabelFrame(self.contenido, text=nombre, padding=10)

            # Distribuye los reportes en una cuadrícula de dos columnas.
            tarjeta.grid(row=i // 2, column=i % 2, sticky="nsew", padx=5, pady=5)

            # Presenta el ticket promedio como un indicador monetario
            # en lugar de utilizar una gráfica.
            if nombre == "Ticket promedio":
                ttk.Label(tarjeta, text=f"${float(valor):,.2f}", font=("Segoe UI", 26, "bold")).pack(
                    expand=True
                )
                ttk.Label(tarjeta, text="Inscripciones cerradas").pack()
                continue

            # literal_eval interpreta únicamente literales, no ejecuta código.
            datos = ast.literal_eval(valor)

            # Obtiene pares de categoría y valor, independientemente
            # de si los datos recibidos representan un diccionario o una lista.
            pares = datos.items() if isinstance(datos, dict) else datos

            # Representa la distribución de inscripciones por estado
            # mediante una gráfica de anillo.
            if nombre == "Conteo por estado":
                GraficaAnillo(tarjeta, [(str(k), float(v)) for k, v in pares]).pack(fill="both", expand=True)
                continue

            # Utiliza gráficas de barras para los ingresos por tipo
            # y los cursos con mayor cantidad de días contratados.
            # Agrega el símbolo monetario únicamente al reporte de ingresos.
            GraficaBarras(
                tarjeta, [(str(k), float(v)) for k, v in pares], "$" if nombre == "Ingresos por tipo" else ""
            ).pack(fill="both", expand=True)
