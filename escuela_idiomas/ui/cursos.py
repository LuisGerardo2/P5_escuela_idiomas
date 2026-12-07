"""Vista del catálogo y alta de cursos."""

import tkinter as tk
from collections.abc import Callable
from tkinter import messagebox, ttk

from ..app.controlador import TIPOS, Controlador, Fila
from .atributos import descripcion_atributo, etiqueta_atributo
from .componentes import Formulario, Tabla, ejecutar


class VistaCursos(ttk.Frame):
    """Presenta cursos y delega su creación al controlador."""

    def __init__(self, padre: tk.Misc, controlador: Controlador, actualizar: Callable[[], None]) -> None:
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.actualizar = actualizar
        filtros = ttk.Frame(self)
        filtros.pack(fill="x", pady=(0, 10))
        self.texto = tk.StringVar(master=self)
        self.tipo_filtro = tk.StringVar(master=self, value="Todos")
        self.maximo = tk.StringVar(master=self)
        self.filtros_activos: tuple[str, str, float | None] = ("", "Todos", None)
        ttk.Label(filtros, text="Buscar").pack(side="left")
        ttk.Entry(filtros, textvariable=self.texto, width=18).pack(side="left", padx=5)
        ttk.Combobox(
            filtros, textvariable=self.tipo_filtro, values=("Todos", *TIPOS), state="readonly", width=8
        ).pack(side="left", padx=5)
        ttk.Label(filtros, text="Precio máx.").pack(side="left")
        ttk.Entry(filtros, textvariable=self.maximo, width=9).pack(side="left", padx=5)
        self.tabla = Tabla(
            self,
            {
                "clave": "Clave",
                "tipo": "Tipo",
                "nombre": "Curso",
                "precio": "Precio base",
                "descripcion": "Atributo",
            },
        )
        self.tabla.pack(fill="both", expand=True)
        self.dialogo = tk.Toplevel(self)
        self.dialogo.withdraw()
        self.dialogo.title("Nuevo curso")
        self.dialogo.protocol("WM_DELETE_WINDOW", self.dialogo.withdraw)
        ttk.Button(self, text="+ Nuevo curso", command=self._mostrar).pack(
            side="top", anchor="e", before=self.tabla, pady=(0, 10)
        )

        self.formulario = Formulario(self.dialogo, "Registrar curso")
        self.formulario.pack(fill="both", expand=True, padx=18, pady=18)
        self.formulario.campo("tipo", "Modalidad", tuple(TIPOS))
        self.formulario.campo("nombre", "Nombre")
        self.formulario.campo("precio", "Precio base por día")
        self.formulario.campo("atributo", "Horas por semana")
        self.formulario.campos["tipo"].trace_add("write", self._ayuda)
        self._ayuda()
        self.boton_guardar = self.formulario.boton("Registrar curso", self._alta)
        ttk.Button(filtros, text="Buscar", command=self._buscar).pack(side="left", padx=5)

    def _ayuda(self, *_: str) -> None:
        """Muestra la etiqueta del atributo según el tipo de curso."""
        tipo = self.formulario.valor("tipo")
        self.formulario.etiquetas["atributo"].configure(text=etiqueta_atributo(tipo))
        self.formulario.campos["atributo"].set("")

    def _limpiar(self) -> None:
        self.dialogo.title("Nuevo curso")
        self.boton_guardar.configure(text="Registrar curso")
        self.formulario.combos["tipo"].configure(state="readonly")
        self.formulario.combos["tipo"].current(0)
        self.formulario.campos["nombre"].set("")
        self.formulario.campos["precio"].set("")
        self.formulario.campos["atributo"].set("")

    def _mostrar(self) -> None:
        """Abre el formulario en una ventana independiente sin recortar la tabla."""
        self._limpiar()
        self.dialogo.transient(self.winfo_toplevel())
        self.dialogo.deiconify()
        self.dialogo.lift()

    def _alta(self) -> None:
        """Convierte entradas a tipos simples; el dominio valida los valores."""

        def accion() -> str:
            f = self.formulario
            datos = (f.valor("nombre"), f.valor("precio"), f.valor("atributo"))
            self.controlador.alta_curso(f.valor("tipo"), *datos)
            self._limpiar()
            self.dialogo.withdraw()
            return "Registro guardado."

        ejecutar(self, accion, self.actualizar)

    def _buscar(self) -> None:
        try:
            maximo = self.maximo.get()
            filtros = (self.texto.get(), self.tipo_filtro.get(), float(maximo) if maximo else None)
            self._cargar(self.controlador.filtrar_cursos(*filtros))
            self.filtros_activos = filtros
        except ValueError as error:
            messagebox.showerror("Filtro", str(error), parent=self)

    def refrescar(self) -> None:
        self._cargar(self.controlador.filtrar_cursos(*self.filtros_activos))

    def _cargar(self, filas: list[Fila]) -> None:
        self.tabla.cargar(
            [{**fila, "descripcion": descripcion_atributo(fila["tipo"], fila["atributo"])} for fila in filas]
        )
