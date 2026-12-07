"""Vista de alumnos y formulario de alta."""

import tkinter as tk
from collections.abc import Callable
from tkinter import ttk

from ..app.controlador import Controlador
from .componentes import Formulario, Tabla, ejecutar


class VistaAlumnos(ttk.Frame):
    """Presenta alumnos sin acceder al modelo ni a persistencia."""

    def __init__(self, padre: tk.Misc, controlador: Controlador, actualizar: Callable[[], None]) -> None:
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.actualizar = actualizar
        self.tabla = Tabla(self, {"clave": "Clave", "nombre": "Nombre", "correo": "Correo", "nivel": "Nivel"})
        self.tabla.pack(fill="both", expand=True)
        self.dialogo = tk.Toplevel(self)
        self.dialogo.withdraw()
        self.dialogo.title("Nuevo alumno")
        self.dialogo.protocol("WM_DELETE_WINDOW", self.dialogo.withdraw)
        ttk.Button(self, text="+ Nuevo alumno", command=self._mostrar).pack(
            side="top", anchor="e", before=self.tabla, pady=(0, 10)
        )
        self.formulario = Formulario(self.dialogo, "Registrar alumno")
        self.formulario.pack(fill="both", expand=True, padx=18, pady=18)
        self.formulario.campo("nombre", "Nombre")
        self.formulario.campo("correo", "Correo")
        self.formulario.campo("nivel", "Nivel", ("BASICO", "PLATA", "ORO"))
        self.boton_guardar = self.formulario.boton("Registrar alumno", self._alta)

    def _limpiar(self) -> None:
        self.dialogo.title("Nuevo alumno")
        self.boton_guardar.configure(text="Registrar alumno")
        self.formulario.campos["nombre"].set("")
        self.formulario.campos["correo"].set("")
        self.formulario.combos["nivel"].configure(state="readonly")
        self.formulario.combos["nivel"].current(0)

    def _mostrar(self) -> None:
        """Abre el formulario en una ventana independiente sin recortar la tabla."""
        self._limpiar()
        self.dialogo.transient(self.winfo_toplevel())
        self.dialogo.deiconify()
        self.dialogo.lift()

    def _alta(self) -> None:
        """Envía los datos al controlador y muestra el resultado."""

        def accion() -> str:
            f = self.formulario
            datos = (f.valor("nombre"), f.valor("correo"), f.valor("nivel"))
            self.controlador.alta_alumno(*datos)
            self._limpiar()
            self.dialogo.withdraw()
            return "Registro guardado."

        ejecutar(self, accion, self.actualizar)

    def refrescar(self) -> None:
        """Consulta los alumnos registrados."""
        self.tabla.cargar(self.controlador.alumnos())
