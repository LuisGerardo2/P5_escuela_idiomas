"""Paleta y estilos compartidos de la interfaz."""

from tkinter import ttk

FONDO = "#f3f5f9"
OSCURO = "#111827"
ACENTO = "#5046e5"


def configurar(root):
    """Configura estilos sin dependencias gráficas adicionales."""
    s = ttk.Style(root)
    s.theme_use("clam")
    s.configure(".", font=("Segoe UI", 10), background=FONDO, foreground="#172033")
    s.configure("TFrame", background=FONDO)
    s.configure("TButton", padding=(12, 8), background=ACENTO, foreground="white", borderwidth=0)
    s.map(
        "TButton",
        background=[("disabled", "#dce2eb"), ("active", "#4338ca")],
        foreground=[("disabled", "#778395")],
    )
    s.configure("Treeview", background="white", fieldbackground="white", rowheight=32, borderwidth=0)
    s.configure(
        "Treeview.Heading",
        background="#e8edf5",
        foreground="#475569",
        font=("Segoe UI", 10, "bold"),
        padding=8,
    )
    s.map("Treeview", background=[("selected", "#5046e5")], foreground=[("selected", "white")])
    s.configure("TLabelframe", background=FONDO, padding=10)
    s.configure("TLabelframe.Label", font=("Segoe UI", 11, "bold"))
    s.configure("TEntry", padding=5)
    s.configure("TCombobox", padding=5)
