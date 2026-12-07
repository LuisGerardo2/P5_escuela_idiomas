"""Gráficas de barras reutilizables con Canvas; sin dependencias externas."""

import tkinter as tk
from tkinter import ttk


class GraficaBarras(ttk.Frame):
    """Representa valores recibidos, sin calcular estadísticas del dominio.

    Genera barras horizontales cuya longitud es proporcional
    a los valores proporcionados.
    """

    def __init__(self, padre: tk.Misc, datos: list[tuple[str, float]], unidad: str = "") -> None:
        """Inicializa la gráfica con los datos y la unidad de presentación."""
        super().__init__(padre)
        self.datos = datos
        self.unidad = unidad

        # Crea el área sobre la que se dibujarán las barras.
        self.canvas = tk.Canvas(self, background="white", highlightthickness=0, height=150)
        self.canvas.pack(fill="both", expand=True)

        # Redibuja la gráfica cuando cambia el tamaño del Canvas.
        self.canvas.bind("<Configure>", self.dibujar)

    def dibujar(self, evento: tk.Event) -> None:
        """Ajusta la longitud de las barras al espacio disponible."""
        c = self.canvas

        # Elimina los elementos anteriores antes de redibujar.
        c.delete("all")

        # Evita generar una gráfica vacía o dividir entre cero
        # cuando todos los valores son cero.
        if not self.datos or not any(v for _, v in self.datos):
            c.create_text(12, 20, anchor="w", text="Sin valores positivos para mostrar")
            return

        # Utiliza el valor máximo como referencia para escalar las barras.
        maximo = max(v for _, v in self.datos)

        # Calcula el espacio disponible para las barras y su separación vertical.
        ancho = max(10, evento.width - 190)
        paso = max(24, (evento.height - 12) / len(self.datos))

        for i, (nombre, valor) in enumerate(self.datos):
            # Calcula la posición vertical de cada barra.
            y = 6 + i * paso

            # Dibuja la etiqueta y la barra proporcional al valor máximo.
            c.create_text(8, y + 10, anchor="w", text=nombre)
            c.create_rectangle(100, y, 100 + ancho * valor / maximo, y + 20, fill="#287b9c", outline="")

            # Utiliza dos decimales para valores monetarios.
            texto = f"{valor:,.2f}" if self.unidad == "$" else f"{valor:g}"

            # Presenta el valor en el extremo derecho de la gráfica.
            c.create_text(evento.width - 8, y + 10, anchor="e", text=self.unidad + texto)


class GraficaAnillo(ttk.Frame):
    """Distribución proporcional de los conteos entregados por el servicio.

    Representa cada categoría mediante un segmento circular
    y muestra el total de los valores en el centro.
    """

    def __init__(self, padre, datos):
        """Inicializa la gráfica de anillo con los datos proporcionados."""
        super().__init__(padre)
        self.datos = datos

        # Crea el área de dibujo de la gráfica.
        self.canvas = tk.Canvas(self, bg="white", highlightthickness=0, height=150)
        self.canvas.pack(fill="both", expand=True)

        # Redibuja la gráfica cuando cambia el tamaño disponible.
        self.canvas.bind("<Configure>", self.dibujar)

    def dibujar(self, evento):
        """Dibuja los segmentos proporcionales, la leyenda y el total."""
        c = self.canvas
        c.delete("all")

        # Obtiene el total para calcular la proporción de cada segmento.
        total = sum(v for _, v in self.datos)

        # Evita dividir entre cero cuando no existen inscripciones.
        if not total:
            c.create_text(10, 20, anchor="w", text="Sin inscripciones")
            return

        # Define los colores utilizados para distinguir las categorías.
        colores = ["#5046e5", "#0ea5e9", "#16a34a", "#ef4444"]

        # Ajusta el diámetro al espacio disponible, reservando
        # parte del ancho para la leyenda.
        d = max(20, min(evento.height - 20, evento.width * 0.45))

        # Comienza a dibujar los segmentos desde la parte superior.
        inicio = 90

        for i, (nombre, valor) in enumerate(self.datos):
            # Selecciona un color y calcula el ángulo proporcional al total.
            color = colores[i % len(colores)]
            angulo = 360 * valor / total

            # Dibuja un círculo completo cuando una categoría
            # representa prácticamente la totalidad de los valores.
            if angulo >= 359.999:
                c.create_oval(8, 8, 8 + d, 8 + d, fill=color, outline="")

            # Dibuja el segmento únicamente si su ángulo es distinto de cero.
            elif angulo:
                c.create_arc(8, 8, 8 + d, 8 + d, start=inicio, extent=angulo, fill=color, outline="white")

            # Actualiza el ángulo inicial del siguiente segmento.
            inicio += angulo

            # Dibuja la leyenda con el color, nombre y valor de la categoría.
            y = 18 + i * 25
            c.create_rectangle(d + 20, y, d + 30, y + 10, fill=color, outline="")
            c.create_text(d + 36, y + 5, anchor="w", text=f"{nombre}: {valor:g}")

        # Superpone un círculo blanco para obtener la forma de anillo.
        c.create_oval(8 + d * 0.24, 8 + d * 0.24, 8 + d * 0.76, 8 + d * 0.76, fill="white", outline="")

        # Presenta el total de inscripciones en el centro.
        c.create_text(8 + d / 2, 8 + d / 2, text=f"{total:g}", font=("Segoe UI", 20, "bold"))
