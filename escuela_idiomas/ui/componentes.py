"""Componentes reutilizables de presentación, sin reglas del dominio."""

import tkinter as tk
from collections.abc import Callable
from tkinter import messagebox, ttk

from ..app.controlador import Fila


class Tabla(ttk.Frame):
    """Tabla de filas del controlador; conserva la selección al refrescar.

    Centraliza la construcción y actualización de las tablas utilizadas
    por las distintas vistas de la interfaz gráfica.
    """

    def __init__(self, padre: tk.Misc, columnas: dict[str, str]) -> None:
        """Inicializa la tabla con las columnas proporcionadas
        y configura las barras de desplazamiento.
        """
        super().__init__(padre)

        # Conserva las claves y el orden de las columnas.
        self.columnas = tuple(columnas)

        # Muestra únicamente los encabezados y permite seleccionar una fila.
        self.arbol = ttk.Treeview(self, columns=self.columnas, show="headings", selectmode="browse")

        # Configura los encabezados y asigna mayor espacio
        # a las columnas que contienen textos más extensos.
        for clave, titulo in columnas.items():
            self.arbol.heading(clave, text=titulo)
            self.arbol.column(clave, width=220 if clave in ("nombre", "correo", "alumno") else 105)

        # Vincula las barras de desplazamiento con la tabla.
        barra = ttk.Scrollbar(self, orient="vertical", command=self.arbol.yview)
        horizontal = ttk.Scrollbar(self, orient="horizontal", command=self.arbol.xview)
        self.arbol.configure(yscrollcommand=barra.set, xscrollcommand=horizontal.set)

        # Distribuye los componentes dentro del contenedor.
        self.arbol.grid(row=0, column=0, sticky="nsew")
        barra.grid(row=0, column=1, sticky="ns")
        horizontal.grid(row=1, column=0, sticky="ew")

        # Permite que la tabla se expanda al cambiar el tamaño de la ventana.
        self.rowconfigure(0, weight=1)
        self.columnconfigure(0, weight=1)

    def cargar(self, filas: list[Fila]) -> None:
        """Representa datos ya preparados; no calcula importes.

        Reemplaza el contenido de la tabla y conserva la selección
        anterior siempre que la fila continúe existiendo.
        """
        seleccion = self.arbol.selection()
        self.arbol.delete(*self.arbol.get_children())

        # Configura un color alternado para facilitar la lectura de las filas.
        self.arbol.tag_configure("par", background="#f4f7fb")

        for i, fila in enumerate(filas):
            self.arbol.insert(
                "",
                "end",
                iid=fila["clave"],
                values=[fila[c] for c in self.columnas],
                tags=("par",) if i % 2 else (),
            )

        # Restablece la selección si la fila permanece en la tabla.
        if seleccion and self.arbol.exists(seleccion[0]):
            self.arbol.selection_set(seleccion[0])

    def clave(self) -> str:
        """Obtiene la clave de la fila elegida.

        Raises:
            ValueError: si no existe una fila seleccionada.
        """
        seleccion = self.arbol.selection()

        if not seleccion:
            raise ValueError("Selecciona una fila de la tabla.")

        return seleccion[0]


class Formulario(ttk.LabelFrame):
    """Agrupa entradas y listas de selección de una operación.

    Permite construir formularios reutilizables sin depender
    de los datos específicos de cada entidad del dominio.
    """

    def __init__(self, padre: tk.Misc, titulo: str) -> None:
        """Inicializa el contenedor y las colecciones utilizadas
        para administrar los componentes del formulario.
        """
        super().__init__(padre, text=titulo, padding=12)

        # Almacena las variables asociadas a los campos del formulario.
        self.campos: dict[str, tk.StringVar] = {}

        # Conserva las referencias a las etiquetas para modificarlas posteriormente.
        self.etiquetas: dict[str, ttk.Label] = {}

        # Conserva las referencias a las listas de selección.
        self.combos: dict[str, ttk.Combobox] = {}

        # Permite que los campos se expandan horizontalmente.
        self.columnconfigure(1, weight=1)

    def campo(self, clave: str, etiqueta: str, opciones: tuple[str, ...] = ()) -> None:
        """Crea un campo de texto o una lista de valores permitidos por la UI.

        Si se proporcionan opciones, utiliza una lista de selección;
        de lo contrario, crea una entrada de texto.
        """
        # Determina la posición del nuevo campo según los existentes.
        fila = len(self.campos)

        # Vincula el campo con una variable para consultar
        # o modificar su contenido posteriormente.
        variable = tk.StringVar(master=self, value=opciones[0] if opciones else "")
        self.campos[clave] = variable

        # Crea y posiciona la etiqueta correspondiente al campo.
        self.etiquetas[clave] = ttk.Label(self, text=etiqueta)
        self.etiquetas[clave].grid(row=fila, column=0, sticky="w", padx=(0, 10), pady=4)

        if opciones:
            # Restringe la entrada a las opciones proporcionadas.
            widget = ttk.Combobox(self, textvariable=variable, values=opciones, state="readonly")
            self.combos[clave] = widget
        else:
            widget = ttk.Entry(self, textvariable=variable)

        widget.grid(row=fila, column=1, sticky="ew", pady=4)

    def valor(self, clave: str) -> str:
        """Lee el texto introducido.

        Recupera el contenido actual del campo identificado por su clave.
        """
        return self.campos[clave].get()

    def boton(self, texto: str, accion: Callable[[], None]) -> ttk.Button:
        """Añade el botón de ejecución.

        Asocia una función al botón y devuelve su referencia
        para permitir modificaciones posteriores.
        """
        boton = ttk.Button(self, text=texto, command=accion)

        # Coloca el botón debajo de los campos, ocupando ambas columnas.
        boton.grid(row=len(self.campos), column=0, columnspan=2, sticky="ew", pady=(10, 0))

        return boton


def ejecutar(padre: tk.Misc, accion: Callable[[], str], actualizar: Callable[[], None]) -> None:
    """Traduce errores del controlador a mensajes y refresca tras una operación.

    Centraliza el manejo de excepciones y la presentación de mensajes
    para evitar repetir este comportamiento en las distintas vistas.
    """
    try:
        # Ejecuta la operación y actualiza la interfaz.
        mensaje = accion()
        actualizar()

    except Exception as error:
        # Informa al usuario si ocurre un error durante la operación.
        messagebox.showerror("No se pudo completar la operación", str(error), parent=padre)

    else:
        # Muestra la confirmación si no se produjo ninguna excepción.
        messagebox.showinfo("Operación completada", mensaje, parent=padre)
