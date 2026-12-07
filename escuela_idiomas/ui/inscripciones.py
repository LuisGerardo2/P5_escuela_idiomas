"""Vista de inscripciones: apertura, líneas y cambios de estado."""

import tkinter as tk
from collections.abc import Callable
from tkinter import ttk

from ..app.controlador import Controlador
from .atributos import descripcion_atributo
from .componentes import Formulario, Tabla, ejecutar


class VistaInscripciones(ttk.Frame):
    """Delega todas las transiciones y cálculos al controlador.

    Permite consultar inscripciones, visualizar sus líneas, crear nuevas
    inscripciones y solicitar cambios de estado.
    """

    def __init__(self, padre: tk.Misc, controlador: Controlador, actualizar: Callable[[], None]) -> None:
        """Inicializa la tabla de inscripciones y los formularios
        correspondientes a las operaciones disponibles.
        """
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.actualizar = actualizar

        # El contenido completo puede desplazarse si la ventana es pequeña.
        lienzo = tk.Canvas(self, highlightthickness=0)
        barra = ttk.Scrollbar(self, orient="vertical", command=lienzo.yview)
        lienzo.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        lienzo.pack(side="left", fill="both", expand=True)

        # Crea un contenedor dentro del Canvas para alojar los componentes.
        contenido = ttk.Frame(lienzo)
        ventana = lienzo.create_window((0, 0), window=contenido, anchor="nw")

        # Actualiza la región de desplazamiento cuando cambia el contenido.
        contenido.bind("<Configure>", lambda _: lienzo.configure(scrollregion=lienzo.bbox("all")))

        # Ajusta el ancho del contenido al espacio disponible.
        lienzo.bind("<Configure>", lambda e: lienzo.itemconfigure(ventana, width=e.width))

        # Define las columnas de la tabla de inscripciones.
        self.tabla = Tabla(
            contenido,
            {
                "clave": "Clave",
                "alumno": "Alumno",
                "fecha": "Fecha",
                "estado": "Estado",
                "lineas": "Líneas",
                "total": "Total",
            },
        )

        self.tabla.arbol.configure(height=6)
        ttk.Button(self.tabla, text="Ver detalle", command=self._detalle).grid(row=2, column=0, sticky="e")
        self.tabla.pack(fill="x")

        # Actualiza las acciones disponibles cuando cambia la selección.
        self.tabla.arbol.bind("<<TreeviewSelect>>", lambda _: self._seleccion())

        # Muestra un resumen de la inscripción seleccionada.
        self.detalle = ttk.Label(contenido, text="Selecciona una inscripción")
        self.detalle.pack(anchor="w", pady=8)

        # Formulario para crear una inscripción sin depender de la selección.
        self.apertura = Formulario(contenido, "Nueva inscripción (independiente de la selección)")
        self.apertura.pack(fill="x", pady=4)
        self.apertura.campo("alumno", "Alumno", ("",))
        self.apertura.boton("Crear nueva inscripción", self._abrir)

        # Formulario para agregar cursos a la inscripción seleccionada.
        self.linea = Formulario(contenido, "Agregar línea a la inscripción seleccionada")
        self.linea.pack(fill="x", pady=4)
        self.linea.campo("curso", "Curso", ("",))
        self.linea.campo("dias", "Días")
        self.linea.campos["dias"].set("1")
        self.boton_linea = self.linea.boton("Agregar línea", self._agregar)

        # Formulario para solicitar una transición de estado.
        self.estado = Formulario(contenido, "Cambiar estado")
        self.estado.pack(fill="x", pady=4)
        self.estado.campo("estado", "Nuevo estado", ("",))
        self.boton_estado = self.estado.boton("Cambiar estado", self._cambiar)

        # Almacena las filas mediante su clave para facilitar su consulta.
        self.filas = {}

        # Establece las acciones disponibles al iniciar la vista.
        self._seleccion()

    def _seleccion(self) -> None:
        """Habilita acciones según el estado informado por el controlador.

        Actualiza el resumen de la inscripción seleccionada y los
        componentes correspondientes a las operaciones permitidas.
        """
        seleccion = self.tabla.arbol.selection()

        # Recupera los datos de la inscripción seleccionada.
        fila = self.filas.get(seleccion[0], {}) if seleccion else {}
        estado = fila.get("estado", "")

        # Consulta las transiciones disponibles y si admite nuevas líneas.
        opciones, admite_lineas = self.controlador.acciones_inscripcion(fila.get("clave", ""))

        self.detalle.configure(
            text=f"{fila['clave']} · {estado} · Total ${fila['total']}"
            if fila
            else "Selecciona una inscripción"
        )

        # Habilita o deshabilita los componentes para agregar líneas.
        self.boton_linea.configure(state="normal" if admite_lineas else "disabled")
        self.linea.combos["curso"].configure(state="readonly" if admite_lineas else "disabled")

        # Actualiza las opciones de cambio de estado.
        self.boton_estado.configure(state="normal" if opciones else "disabled")
        self.estado.combos["estado"].configure(values=opciones, state="readonly" if opciones else "disabled")

        # Conserva el estado elegido únicamente si continúa disponible.
        if self.estado.valor("estado") not in opciones:
            self.estado.campos["estado"].set(opciones[0] if opciones else "")

    def _detalle(self) -> None:
        """Consulta las líneas de la inscripción seleccionada
        y las presenta en una ventana independiente.
        """

        def accion() -> str:
            """Recupera los datos del controlador y construye la tabla de detalle."""
            clave = self.tabla.clave()
            filas = self.controlador.detalle_inscripcion(clave)

            # Crea una ventana independiente para mostrar las líneas.
            ventana = tk.Toplevel(self)
            ventana.title(f"Detalle de {clave}")
            ventana.geometry("900x400")

            tabla = Tabla(
                ventana,
                {
                    "nombre": "Curso",
                    "tipo": "Tipo",
                    "atributo": "Atributo",
                    "dias": "Días",
                    "importe": "Importe",
                },
            )
            tabla.pack(fill="both", expand=True, padx=12, pady=12)

            # Agrega la unidad correspondiente al atributo de cada curso
            # sin modificar los datos originales.
            tabla.cargar(
                [{**fila, "atributo": descripcion_atributo(fila["tipo"], fila["atributo"])} for fila in filas]
            )

            # Presenta el resumen de la inscripción debajo de la tabla.
            ttk.Label(ventana, text=self.detalle.cget("text")).pack(pady=8)
            return "Detalle consultado."

        try:
            accion()
        except ValueError as error:
            from tkinter import messagebox

            # Informa si no existe una selección válida.
            messagebox.showerror("Selección", str(error), parent=self)

    def _abrir(self) -> None:
        """Abre una inscripción para el alumno elegido.

        Extrae la clave del alumno seleccionado y delega
        la creación de la inscripción al controlador.
        """
        ejecutar(
            self,
            lambda: (
                "Inscripción abierta: "
                + self.controlador.abrir(self.apertura.valor("alumno").split(" | ", 1)[0])
            ),
            self._tras_abrir,
        )

    def _tras_abrir(self) -> None:
        """Actualiza la interfaz y limpia la selección del alumno
        después de crear una inscripción.
        """
        self.actualizar()
        self.apertura.campos["alumno"].set("")

    def _agregar(self) -> None:
        """Envía clave, curso y días sin validar reglas de negocio."""

        def accion() -> str:
            """Solicita la incorporación de una línea y limpia
            los campos después de completar la operación.
            """
            # Extrae la clave del curso a partir del texto del selector.
            self.controlador.agregar(
                self.tabla.clave(), self.linea.valor("curso").split(" | ", 1)[0], self.linea.valor("dias")
            )

            self.linea.campos["dias"].set("")
            self.linea.campos["curso"].set("")
            return "Línea agregada."

        ejecutar(self, accion, self._tras_agregar)

    def _tras_agregar(self) -> None:
        """Actualiza la interfaz y limpia la selección del curso
        después de agregar una línea.
        """
        self.actualizar()
        self.linea.campos["curso"].set("")

    def _cambiar(self) -> None:
        """Solicita la transición; el dominio decide si es válida."""

        def accion() -> str:
            """Envía la clave de la inscripción y el estado solicitado
            al controlador.
            """
            self.controlador.cambiar(self.tabla.clave(), self.estado.valor("estado"))
            return "Estado actualizado."

        ejecutar(self, accion, self.actualizar)

    def refrescar(self) -> None:
        """Actualiza tabla y selectores conservando las elecciones vigentes."""

        # Recupera las inscripciones y las indexa mediante su clave.
        filas = self.controlador.inscripciones()
        self.filas = {f["clave"]: f for f in filas}

        # Actualiza la tabla y las acciones de la inscripción seleccionada.
        self.tabla.cargar(filas)
        self._seleccion()

        # Actualiza los selectores de alumnos y cursos utilizando
        # los datos proporcionados por el controlador.
        for formulario, campo, filas in (
            (self.apertura, "alumno", self.controlador.alumnos()),
            (self.linea, "curso", self.controlador.cursos()),
        ):
            # Combina la clave y el nombre para facilitar la identificación.
            opciones = tuple(f"{fila['clave']} | {fila['nombre']}" for fila in filas)
            formulario.combos[campo].configure(values=opciones)

            # Conserva la selección anterior si continúa disponible;
            # de lo contrario, selecciona la primera opción.
            if formulario.valor(campo) not in opciones:
                formulario.campos[campo].set(opciones[0] if opciones else "")
