"""Vista del catálogo y alta de cursos."""

import tkinter as tk
from collections.abc import Callable
from tkinter import messagebox, ttk

from ..app.controlador import TIPOS, Controlador, Fila
from .atributos import descripcion_atributo, etiqueta_atributo
from .componentes import Formulario, Tabla, ejecutar


class VistaCursos(ttk.Frame):
    """Presenta cursos y delega su creación al controlador.

    Permite consultar, filtrar y registrar cursos sin acceder
    directamente al modelo del dominio ni a la persistencia.
    """

    def __init__(self, padre: tk.Misc, controlador: Controlador, actualizar: Callable[[], None]) -> None:
        """Inicializa la vista del catálogo, los filtros de búsqueda
        y el formulario para registrar cursos.
        """
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.actualizar = actualizar

        # Crea el contenedor de los filtros de búsqueda.
        filtros = ttk.Frame(self)
        filtros.pack(fill="x", pady=(0, 10))

        # Variables asociadas a los criterios de búsqueda.
        self.texto = tk.StringVar(master=self)
        self.tipo_filtro = tk.StringVar(master=self, value="Todos")
        self.maximo = tk.StringVar(master=self)

        # Conserva los últimos filtros aplicados correctamente
        # para mantenerlos al actualizar la tabla.
        self.filtros_activos: tuple[str, str, float | None] = ("", "Todos", None)

        # Construye los campos de búsqueda por nombre, tipo y precio máximo.
        ttk.Label(filtros, text="Buscar").pack(side="left")
        ttk.Entry(filtros, textvariable=self.texto, width=18).pack(side="left", padx=5)

        ttk.Combobox(
            filtros, textvariable=self.tipo_filtro, values=("Todos", *TIPOS), state="readonly", width=8
        ).pack(side="left", padx=5)

        ttk.Label(filtros, text="Precio máx.").pack(side="left")
        ttk.Entry(filtros, textvariable=self.maximo, width=9).pack(side="left", padx=5)

        # Define las columnas de la tabla del catálogo.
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

        # Crea una ventana independiente para el formulario,
        # inicialmente oculta y reutilizable.
        self.dialogo = tk.Toplevel(self)
        self.dialogo.withdraw()
        self.dialogo.title("Nuevo curso")
        self.dialogo.protocol("WM_DELETE_WINDOW", self.dialogo.withdraw)

        # Coloca el botón de alta por encima de la tabla.
        ttk.Button(self, text="+ Nuevo curso", command=self._mostrar).pack(
            side="top", anchor="e", before=self.tabla, pady=(0, 10)
        )

        # Construye el formulario con los datos necesarios para registrar un curso.
        self.formulario = Formulario(self.dialogo, "Registrar curso")
        self.formulario.pack(fill="both", expand=True, padx=18, pady=18)
        self.formulario.campo("tipo", "Modalidad", tuple(TIPOS))
        self.formulario.campo("nombre", "Nombre")
        self.formulario.campo("precio", "Precio base por día")
        self.formulario.campo("atributo", "Horas por semana")

        # Detecta cambios en el tipo de curso para actualizar
        # automáticamente la etiqueta del atributo correspondiente.
        self.formulario.campos["tipo"].trace_add("write", self._ayuda)
        self._ayuda()

        # Asocia los botones con las operaciones de registro y búsqueda.
        self.boton_guardar = self.formulario.boton("Registrar curso", self._alta)
        ttk.Button(filtros, text="Buscar", command=self._buscar).pack(side="left", padx=5)

    def _ayuda(self, *_: str) -> None:
        """Muestra la etiqueta del atributo según el tipo de curso.

        Limpia el valor anterior para evitar conservar datos
        correspondientes a otro subtipo.
        """
        tipo = self.formulario.valor("tipo")
        self.formulario.etiquetas["atributo"].configure(text=etiqueta_atributo(tipo))
        self.formulario.campos["atributo"].set("")

    def _limpiar(self) -> None:
        """Restablece los campos del formulario para realizar un nuevo registro."""
        self.dialogo.title("Nuevo curso")
        self.boton_guardar.configure(text="Registrar curso")

        # Restablece la modalidad predeterminada.
        self.formulario.combos["tipo"].configure(state="readonly")
        self.formulario.combos["tipo"].current(0)

        self.formulario.campos["nombre"].set("")
        self.formulario.campos["precio"].set("")
        self.formulario.campos["atributo"].set("")

    def _mostrar(self) -> None:
        """Abre el formulario en una ventana independiente sin recortar la tabla."""
        self._limpiar()

        # Asocia el diálogo con la ventana principal.
        self.dialogo.transient(self.winfo_toplevel())

        # Muestra el diálogo y lo coloca en primer plano.
        self.dialogo.deiconify()
        self.dialogo.lift()

    def _alta(self) -> None:
        """Convierte entradas a tipos simples; el dominio valida los valores."""

        def accion() -> str:
            """Recupera los datos del formulario, solicita el registro
            al controlador y oculta el diálogo si la operación es exitosa.
            """
            f = self.formulario
            datos = (f.valor("nombre"), f.valor("precio"), f.valor("atributo"))

            # Desempaqueta los datos y delega la creación del curso.
            self.controlador.alta_curso(f.valor("tipo"), *datos)

            self._limpiar()
            self.dialogo.withdraw()
            return "Registro guardado."

        # Centraliza el manejo de errores, la confirmación
        # del registro y la actualización de la interfaz.
        ejecutar(self, accion, self.actualizar)

    def _buscar(self) -> None:
        """Recupera los criterios de búsqueda y solicita al controlador
        los cursos que cumplen con ellos.
        """
        try:
            maximo = self.maximo.get()

            # Convierte el precio máximo a float cuando se proporciona.
            # None indica que no se aplicará este criterio.
            filtros = (
                self.texto.get(),
                self.tipo_filtro.get(),
                float(maximo) if maximo else None,
            )

            self._cargar(self.controlador.filtrar_cursos(*filtros))

            # Conserva los filtros únicamente si la búsqueda fue exitosa.
            self.filtros_activos = filtros

        except ValueError as error:
            messagebox.showerror("Filtro", str(error), parent=self)

    def refrescar(self) -> None:
        """Actualiza la tabla conservando los últimos filtros aplicados."""
        self._cargar(self.controlador.filtrar_cursos(*self.filtros_activos))

    def _cargar(self, filas: list[Fila]) -> None:
        """Prepara la descripción de los atributos de cada curso
        y carga las filas resultantes en la tabla.
        """
        # Desempaqueta cada diccionario y agrega una descripción
        # del atributo sin modificar los datos originales.
        self.tabla.cargar(
            [
                {
                    **fila,
                    "descripcion": descripcion_atributo(fila["tipo"], fila["atributo"]),
                }
                for fila in filas
            ]
        )
