"""Componentes reutilizables de presentación, sin reglas del dominio."""

import tkinter as tk
from collections.abc import Callable
from tkinter import messagebox, ttk

from ..app.controlador import Fila


class Tabla(ttk.Frame):
    """Tabla de filas del controlador; conserva la selección al refrescar."""

    def __init__(self, padre: tk.Misc, columnas: dict[str, str]) -> None:
        super().__init__(padre)
        self.columnas = tuple(columnas)
        self.arbol = ttk.Treeview(self, columns=self.columnas, show="headings", selectmode="browse")
        for clave, titulo in columnas.items():
            self.arbol.heading(clave, text=titulo)
            self.arbol.column(clave, width=220 if clave in ("nombre", "correo", "alumno") else 105)
        barra = ttk.Scrollbar(self, orient="vertical", command=self.arbol.yview)
        horizontal = ttk.Scrollbar(self, orient="horizontal", command=self.arbol.xview)
        self.arbol.configure(yscrollcommand=barra.set, xscrollcommand=horizontal.set)
        self.arbol.grid(row=0, column=0, sticky="nsew")
        barra.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

    def cargar(self, filas: list[Fila]) -> None:
        """Representa datos ya preparados; no calcula importes."""
        seleccion = self.arbol.selection()
        self.arbol.delete(*self.arbol.get_children())
        self.arbol.tag_configure("par", background="#f4f7fb")
        for i, fila in enumerate(filas):
            self.arbol.insert(
                "",
                "end",
                iid=fila["clave"],
                values=[fila[c] for c in self.columnas],
                tags=("par",) if i % 2 else (),
            )
        if seleccion and self.arbol.exists(seleccion[0]):
            self.arbol.selection_set(seleccion[0])

    def clave(self) -> str:
        """Obtiene la clave de la fila elegida."""
        seleccion = self.arbol.selection()
        if not seleccion:
            raise ValueError("Selecciona una fila de la tabla.")
        return seleccion[0]


class Formulario(ttk.LabelFrame):
    """Agrupa entradas y listas de selección de una operación."""

    def __init__(self, padre: tk.Misc, titulo: str) -> None:
        super().__init__(padre, text=titulo, padding=12)
        self.campos: dict[str, tk.StringVar] = {}
        self.etiquetas: dict[str, ttk.Label] = {}
        self.combos: dict[str, ttk.Combobox] = {}
        self.columnconfigure(1, weight=1)

    def campo(self, clave: str, etiqueta: str, opciones: tuple[str, ...] = ()) -> None:
        """Crea un campo de texto o una lista de valores permitidos por la UI."""
        fila = len(self.campos)
        variable = tk.StringVar(master=self, value=opciones[0] if opciones else "")
        self.campos[clave] = variable
        self.etiquetas[clave] = ttk.Label(self, text=etiqueta)
        self.etiquetas[clave].grid(row=fila, column=0, sticky="w", padx=(0, 10), pady=4)
        if opciones:
            widget = ttk.Combobox(self, textvariable=variable, values=opciones, state="readonly")
            self.combos[clave] = widget
        else:
            widget = ttk.Entry(self, textvariable=variable)
        widget.grid(row=fila, column=1, sticky="ew", pady=4)

    def valor(self, clave: str) -> str:
        """Lee el texto introducido."""
        return self.campos[clave].get()

    def boton(self, texto: str, accion: Callable[[], None]) -> ttk.Button:
        """Añade el botón de ejecución."""
        boton = ttk.Button(self, text=texto, command=accion)
        boton.grid(row=len(self.campos), column=0, columnspan=2, sticky="ew", pady=(10, 0))
        return boton


def ejecutar(padre: tk.Misc, accion: Callable[[], str], actualizar: Callable[[], None]) -> None:
    """Traduce errores del controlador a mensajes y refresca tras una operación."""
    try:
        mensaje = accion()
        actualizar()
    except Exception as error:
        messagebox.showerror("No se pudo completar la operación", str(error), parent=padre)
    else:
        messagebox.showinfo("Operación completada", mensaje, parent=padre)
