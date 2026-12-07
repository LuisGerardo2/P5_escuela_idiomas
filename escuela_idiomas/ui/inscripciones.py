"""Vista de inscripciones: apertura, líneas y cambios de estado."""

import tkinter as tk
from collections.abc import Callable
from tkinter import ttk

from ..app.controlador import Controlador
from .atributos import descripcion_atributo
from .componentes import Formulario, Tabla, ejecutar


class VistaInscripciones(ttk.Frame):
    """Delega todas las transiciones y cálculos al controlador."""

    def __init__(self, padre: tk.Misc, controlador: Controlador, actualizar: Callable[[], None]) -> None:
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.actualizar = actualizar
        # El contenido completo puede desplazarse si la ventana es pequeña.
        lienzo = tk.Canvas(self, highlightthickness=0)
        barra = ttk.Scrollbar(self, orient="vertical", command=lienzo.yview)
        lienzo.configure(yscrollcommand=barra.set)
        barra.pack(side="right", fill="y")
        lienzo.pack(side="left", fill="both", expand=True)
        contenido = ttk.Frame(lienzo)
        ventana = lienzo.create_window((0, 0), window=contenido, anchor="nw")
        contenido.bind("<Configure>", lambda _: lienzo.configure(scrollregion=lienzo.bbox("all")))
        lienzo.bind("<Configure>", lambda e: lienzo.itemconfigure(ventana, width=e.width))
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
        self.tabla.arbol.bind("<<TreeviewSelect>>", lambda _: self._seleccion())
        self.detalle = ttk.Label(contenido, text="Selecciona una inscripción")
        self.detalle.pack(anchor="w", pady=8)
        self.apertura = Formulario(contenido, "Nueva inscripción (independiente de la selección)")
        self.apertura.pack(fill="x", pady=4)
        self.apertura.campo("alumno", "Alumno", ("",))
        self.apertura.boton("Crear nueva inscripción", self._abrir)
        self.linea = Formulario(contenido, "Agregar línea a la inscripción seleccionada")
        self.linea.pack(fill="x", pady=4)
        self.linea.campo("curso", "Curso", ("",))
        self.linea.campo("dias", "Días")
        self.linea.campos["dias"].set("1")
        self.boton_linea = self.linea.boton("Agregar línea", self._agregar)
        self.estado = Formulario(contenido, "Cambiar estado")
        self.estado.pack(fill="x", pady=4)
        self.estado.campo("estado", "Nuevo estado", ("",))
        self.boton_estado = self.estado.boton("Cambiar estado", self._cambiar)
        self.filas = {}
        self._seleccion()

    def _seleccion(self) -> None:
        """Habilita acciones según el estado informado por el controlador."""
        seleccion = self.tabla.arbol.selection()
        fila = self.filas.get(seleccion[0], {}) if seleccion else {}
        estado = fila.get("estado", "")
        opciones, admite_lineas = self.controlador.acciones_inscripcion(fila.get("clave", ""))
        self.detalle.configure(
            text=f"{fila['clave']} · {estado} · Total ${fila['total']}"
            if fila
            else "Selecciona una inscripción"
        )
        self.boton_linea.configure(state="normal" if admite_lineas else "disabled")
        self.linea.combos["curso"].configure(state="readonly" if admite_lineas else "disabled")
        self.boton_estado.configure(state="normal" if opciones else "disabled")
        self.estado.combos["estado"].configure(values=opciones, state="readonly" if opciones else "disabled")
        if self.estado.valor("estado") not in opciones:
            self.estado.campos["estado"].set(opciones[0] if opciones else "")

    def _detalle(self) -> None:
        def accion() -> str:
            clave = self.tabla.clave()
            filas = self.controlador.detalle_inscripcion(clave)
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
            tabla.cargar(
                [{**fila, "atributo": descripcion_atributo(fila["tipo"], fila["atributo"])} for fila in filas]
            )
            ttk.Label(ventana, text=self.detalle.cget("text")).pack(pady=8)
            return "Detalle consultado."

        try:
            accion()
        except ValueError as error:
            from tkinter import messagebox

            messagebox.showerror("Selección", str(error), parent=self)

    def _abrir(self) -> None:
        """Abre una inscripción para el alumno elegido."""
        ejecutar(
            self,
            lambda: (
                "Inscripción abierta: "
                + self.controlador.abrir(self.apertura.valor("alumno").split(" | ", 1)[0])
            ),
            self._tras_abrir,
        )

    def _tras_abrir(self) -> None:
        self.actualizar()
        self.apertura.campos["alumno"].set("")

    def _agregar(self) -> None:
        """Envía clave, curso y días sin validar reglas de negocio."""

        def accion() -> str:
            self.controlador.agregar(
                self.tabla.clave(), self.linea.valor("curso").split(" | ", 1)[0], self.linea.valor("dias")
            )
            self.linea.campos["dias"].set("")
            self.linea.campos["curso"].set("")
            return "Línea agregada."

        ejecutar(self, accion, self._tras_agregar)

    def _tras_agregar(self) -> None:
        self.actualizar()
        self.linea.campos["curso"].set("")

    def _cambiar(self) -> None:
        """Solicita la transición; el dominio decide si es válida."""

        def accion() -> str:
            self.controlador.cambiar(self.tabla.clave(), self.estado.valor("estado"))
            return "Estado actualizado."

        ejecutar(self, accion, self.actualizar)

    def refrescar(self) -> None:
        """Actualiza tabla y selectores conservando las elecciones vigentes."""
        filas = self.controlador.inscripciones()
        self.filas = {f["clave"]: f for f in filas}
        self.tabla.cargar(filas)
        self._seleccion()
        for formulario, campo, filas in (
            (self.apertura, "alumno", self.controlador.alumnos()),
            (self.linea, "curso", self.controlador.cursos()),
        ):
            opciones = tuple(f"{fila['clave']} | {fila['nombre']}" for fila in filas)
            formulario.combos[campo].configure(values=opciones)
            if formulario.valor(campo) not in opciones:
                formulario.campos[campo].set(opciones[0] if opciones else "")
