"""Gráficas de barras reutilizables con Canvas; sin dependencias externas."""

import tkinter as tk
from tkinter import ttk


class GraficaBarras(ttk.Frame):
    """Representa valores recibidos, sin calcular estadísticas del dominio."""

    def __init__(self, padre: tk.Misc, datos: list[tuple[str, float]], unidad: str = "") -> None:
        super().__init__(padre)
        self.datos = datos
        self.unidad = unidad
        self.canvas = tk.Canvas(self, background="white", highlightthickness=0, height=150)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.dibujar)

    def dibujar(self, evento: tk.Event) -> None:
        """Ajusta la longitud de las barras al espacio disponible."""
        c = self.canvas
        c.delete("all")
        if not self.datos or not any(v for _, v in self.datos):
            c.create_text(12, 20, anchor="w", text="Sin valores positivos para mostrar")
            return
        maximo = max(v for _, v in self.datos)
        ancho = max(10, evento.width - 190)
        paso = max(24, (evento.height - 12) / len(self.datos))
        for i, (nombre, valor) in enumerate(self.datos):
            y = 6 + i * paso
            c.create_text(8, y + 10, anchor="w", text=nombre)
            c.create_rectangle(100, y, 100 + ancho * valor / maximo, y + 20, fill="#287b9c", outline="")
            texto = f"{valor:,.2f}" if self.unidad == "$" else f"{valor:g}"
            c.create_text(evento.width - 8, y + 10, anchor="e", text=self.unidad + texto)


class GraficaAnillo(ttk.Frame):
    """Distribución proporcional de los conteos entregados por el servicio."""

    def __init__(self, padre, datos):
        super().__init__(padre)
        self.datos = datos
        self.canvas = tk.Canvas(self, bg="white", highlightthickness=0, height=150)
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", self.dibujar)

    def dibujar(self, evento):
        c = self.canvas
        c.delete("all")
        total = sum(v for _, v in self.datos)
        if not total:
            c.create_text(10, 20, anchor="w", text="Sin inscripciones")
            return
        colores = ["#5046e5", "#0ea5e9", "#16a34a", "#ef4444"]
        d = max(20, min(evento.height - 20, evento.width * 0.45))
        inicio = 90
        for i, (nombre, valor) in enumerate(self.datos):
            color = colores[i % len(colores)]
            angulo = 360 * valor / total
            if angulo >= 359.999:
                c.create_oval(8, 8, 8 + d, 8 + d, fill=color, outline="")
            elif angulo:
                c.create_arc(8, 8, 8 + d, 8 + d, start=inicio, extent=angulo, fill=color, outline="white")
            inicio += angulo
            y = 18 + i * 25
            c.create_rectangle(d + 20, y, d + 30, y + 10, fill=color, outline="")
            c.create_text(d + 36, y + 5, anchor="w", text=f"{nombre}: {valor:g}")
        c.create_oval(8 + d * 0.24, 8 + d * 0.24, 8 + d * 0.76, 8 + d * 0.76, fill="white", outline="")
        c.create_text(8 + d / 2, 8 + d / 2, text=f"{total:g}", font=("Segoe UI", 20, "bold"))
