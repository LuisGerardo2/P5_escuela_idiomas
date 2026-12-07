"""Vista de alumnos y formulario de alta."""

import tkinter as tk
from collections.abc import Callable
from tkinter import ttk

from ..app.controlador import Controlador
from .componentes import Formulario, Tabla, ejecutar


class VistaAlumnos(ttk.Frame):
    """Presenta alumnos sin acceder al modelo ni a persistencia.

    Permite consultar y registrar alumnos mediante el controlador,
    manteniendo separada la interfaz gráfica de la lógica de negocio.
    """

    def __init__(self, padre: tk.Misc, controlador: Controlador, actualizar: Callable[[], None]) -> None:
        """Inicializa la vista, la tabla de alumnos y el formulario de alta.

        Recibe una referencia al controlador y una función para actualizar
        la interfaz después de realizar una operación.
        """
        super().__init__(padre, padding=16)
        self.controlador = controlador
        self.actualizar = actualizar

        # Define las columnas de la tabla de alumnos.
        self.tabla = Tabla(self, {"clave": "Clave", "nombre": "Nombre", "correo": "Correo", "nivel": "Nivel"})
        self.tabla.pack(fill="both", expand=True)

        # Crea una ventana independiente para el formulario,
        # inicialmente oculta.
        self.dialogo = tk.Toplevel(self)
        self.dialogo.withdraw()
        self.dialogo.title("Nuevo alumno")

        # Oculta la ventana al cerrarla en lugar de destruirla,
        # permitiendo reutilizar el formulario.
        self.dialogo.protocol("WM_DELETE_WINDOW", self.dialogo.withdraw)

        # Coloca el botón de alta por encima de la tabla.
        ttk.Button(self, text="+ Nuevo alumno", command=self._mostrar).pack(
            side="top", anchor="e", before=self.tabla, pady=(0, 10)
        )

        # Construye el formulario con los datos necesarios para el alta.
        self.formulario = Formulario(self.dialogo, "Registrar alumno")
        self.formulario.pack(fill="both", expand=True, padx=18, pady=18)
        self.formulario.campo("nombre", "Nombre")
        self.formulario.campo("correo", "Correo")
        self.formulario.campo("nivel", "Nivel", ("BASICO", "PLATA", "ORO"))

        # Asocia el botón de registro con el método de alta.
        self.boton_guardar = self.formulario.boton("Registrar alumno", self._alta)

    def _limpiar(self) -> None:
        """Restablece el formulario a su estado inicial para un nuevo registro."""
        self.dialogo.title("Nuevo alumno")
        self.boton_guardar.configure(text="Registrar alumno")
        self.formulario.campos["nombre"].set("")
        self.formulario.campos["correo"].set("")

        # Restringe la selección a los niveles disponibles
        # y establece BASICO como valor predeterminado.
        self.formulario.combos["nivel"].configure(state="readonly")
        self.formulario.combos["nivel"].current(0)

    def _mostrar(self) -> None:
        """Abre el formulario en una ventana independiente sin recortar la tabla."""
        self._limpiar()

        # Asocia el diálogo con la ventana principal.
        self.dialogo.transient(self.winfo_toplevel())

        # Muestra el diálogo y lo coloca por encima de otras ventanas.
        self.dialogo.deiconify()
        self.dialogo.lift()

    def _alta(self) -> None:
        """Envía los datos al controlador y muestra el resultado."""

        def accion() -> str:
            """Recupera los datos del formulario, solicita el registro
            y restablece la ventana después de una operación exitosa.
            """
            f = self.formulario
            datos = (f.valor("nombre"), f.valor("correo"), f.valor("nivel"))

            # Desempaqueta los datos para enviarlos al controlador.
            self.controlador.alta_alumno(*datos)

            self._limpiar()
            self.dialogo.withdraw()
            return "Registro guardado."

        # Delega la ejecución, el manejo de errores y la actualización
        # de la interfaz al componente reutilizable.
        ejecutar(self, accion, self.actualizar)

    def refrescar(self) -> None:
        """Consulta los alumnos registrados.

        Actualiza el contenido de la tabla con los datos
        proporcionados por el controlador.
        """
        self.tabla.cargar(self.controlador.alumnos())
