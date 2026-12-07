"""Paleta y estilos compartidos de la interfaz."""

from tkinter import ttk

# Colores principales utilizados para mantener una apariencia uniforme.
FONDO = "#f3f5f9"
OSCURO = "#111827"
ACENTO = "#5046e5"


def configurar(root):
    """Configura estilos sin dependencias gráficas adicionales.

    Centraliza los colores, fuentes, dimensiones y estados visuales
    de los componentes utilizados en la interfaz.
    """
    s = ttk.Style(root)

    # Establece un tema base que permite personalizar los componentes.
    s.theme_use("clam")

    # Define la fuente y los colores predeterminados de la interfaz.
    s.configure(".", font=("Segoe UI", 10), background=FONDO, foreground="#172033")

    # Configura el fondo de los contenedores.
    s.configure("TFrame", background=FONDO)

    # Establece la apariencia general de los botones.
    s.configure("TButton", padding=(12, 8), background=ACENTO, foreground="white", borderwidth=0)

    # Modifica los colores de los botones según su estado.
    s.map(
        "TButton",
        background=[("disabled", "#dce2eb"), ("active", "#4338ca")],
        foreground=[("disabled", "#778395")],
    )

    # Configura el fondo, la altura de las filas y los bordes de las tablas.
    s.configure("Treeview", background="white", fieldbackground="white", rowheight=32, borderwidth=0)

    # Personaliza los encabezados de las tablas.
    s.configure(
        "Treeview.Heading",
        background="#e8edf5",
        foreground="#475569",
        font=("Segoe UI", 10, "bold"),
        padding=8,
    )

    # Distingue visualmente la fila seleccionada.
    s.map("Treeview", background=[("selected", "#5046e5")], foreground=[("selected", "white")])

    # Configura los contenedores de formularios y sus títulos.
    s.configure("TLabelframe", background=FONDO, padding=10)
    s.configure("TLabelframe.Label", font=("Segoe UI", 11, "bold"))

    # Establece el espacio interno de los campos de entrada y selección.
    s.configure("TEntry", padding=5)
    s.configure("TCombobox", padding=5)
