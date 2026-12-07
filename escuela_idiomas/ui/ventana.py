"""Ventana principal: composición de vistas y ciclo de eventos de Tkinter."""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox

from ..app.controlador import Controlador
from .alumnos import VistaAlumnos
from .cursos import VistaCursos
from .eventos import VistaEventos
from .inscripciones import VistaInscripciones
from .reportes import VistaReportes


class Ventana:
    """Recibe el controlador por inyección; no crea servicios ni conexiones.

    Administra las vistas, la navegación y la recepción de eventos
    generados por el sistema.
    """

    def __init__(self, controlador: Controlador, demostracion: bool = False) -> None:
        """Inicializa la ventana principal, construye las vistas
        y configura el sondeo periódico de eventos.
        """
        self.controlador = controlador

        # Crea la ventana principal y establece sus dimensiones.
        self.root = tk.Tk()
        self.root.title("Escuela de idiomas | Gestión académica")
        self.root.geometry("1050x790")
        self.root.minsize(850, 690)

        from .tema import ACENTO, FONDO, OSCURO, configurar

        # Aplica los estilos compartidos de la interfaz.
        configurar(self.root)
        self.root.configure(bg=FONDO)

        # Barra inferior utilizada para informar el estado del sistema
        # y mostrar el último evento recibido.
        self.estado = tk.StringVar(master=self.root, value="Listo · monitor activo")
        ttk.Label(self.root, textvariable=self.estado, padding=8).pack(side="bottom", fill="x")

        # Construye el menú lateral y conserva su ancho establecido.
        menu = tk.Frame(self.root, bg=OSCURO, width=205)
        menu.pack(side="left", fill="y")
        menu.pack_propagate(False)

        tk.Label(
            menu,
            text="ESCUELA DE\nIDIOMAS",
            bg=OSCURO,
            fg="white",
            justify="left",
            font=("Segoe UI", 18, "bold"),
        ).pack(anchor="w", padx=18, pady=(25, 8))

        tk.Label(menu, text="Gestión académica", bg=OSCURO, fg="#a5b4c8").pack(
            anchor="w", padx=18, pady=(0, 25)
        )

        # Informa qué base de datos corresponde al modo de ejecución.
        tk.Label(
            menu,
            text="BD: " + ("datos_demo_monitor.db" if demostracion else "datos.db"),
            bg=OSCURO,
            fg="#a5b4c8",
        ).pack(side="bottom", pady=15)

        # Crea el área principal donde se mostrarán las vistas.
        cuerpo = ttk.Frame(self.root, padding=16)
        cuerpo.pack(side="left", fill="both", expand=True)

        self.titulo = ttk.Label(cuerpo, font=("Segoe UI", 23, "bold"))
        self.titulo.pack(anchor="w", pady=(0, 12))

        panel = ttk.Frame(cuerpo)
        panel.pack(fill="both", expand=True)

        # Inyecta la misma instancia del controlador en todas las vistas.
        # Las vistas que realizan operaciones reciben también la función
        # encargada de actualizar la interfaz.
        self.cursos = VistaCursos(panel, controlador, self.refrescar)
        self.alumnos = VistaAlumnos(panel, controlador, self.refrescar)
        self.inscripciones = VistaInscripciones(panel, controlador, self.refrescar)
        self.reportes = VistaReportes(panel, controlador)
        self.eventos = VistaEventos(panel, controlador, self.refrescar)

        # Relaciona las opciones del menú con sus respectivas vistas.
        self.vistas = {
            "Resumen": self.reportes,
            "Cursos": self.cursos,
            "Alumnos": self.alumnos,
            "Inscripciones": self.inscripciones,
            "Monitor y eventos": self.eventos,
        }

        # Conserva las referencias a los botones para actualizar su apariencia.
        self.botones = {}

        def mostrar(nombre):
            """Oculta las demás vistas y muestra la opción seleccionada.

            Actualiza el título y resalta el botón correspondiente.
            """
            # Oculta las vistas sin destruir sus componentes.
            for vista in self.vistas.values():
                vista.pack_forget()

            self.vistas[nombre].pack(fill="both", expand=True)
            self.titulo.configure(text=nombre)

            # Distingue visualmente la opción activa del menú.
            for clave, boton in self.botones.items():
                boton.configure(bg=ACENTO if clave == nombre else OSCURO)

        # Genera un botón de navegación para cada vista disponible.
        for nombre in self.vistas:
            boton = tk.Button(
                menu,
                text=nombre,
                anchor="w",
                bg=OSCURO,
                fg="white",
                relief="flat",
                activebackground=ACENTO,
                activeforeground="white",
                padx=14,
                pady=12,
                font=("Segoe UI", 11, "bold"),
                # Captura el nombre correspondiente a cada botón
                # para evitar utilizar el último valor del ciclo.
                command=lambda n=nombre: mostrar(n),
            )

            boton.pack(fill="x", padx=12, pady=3)
            self.botones[nombre] = boton

        # Botón para generar un respaldo de las inscripciones.
        ttk.Separator(menu, orient="horizontal").pack(
            fill="x", padx=18, pady=12
        )

        tk.Button(
            menu,
            text="Generar respaldo",
            anchor="w",
            bg=OSCURO,
            fg="white",
            relief="flat",
            activebackground=ACENTO,
            activeforeground="white",
            padx=14,
            pady=12,
            font=("Segoe UI", 11, "bold"),
            command=self.respaldar,
        ).pack(fill="x", padx=12, pady=3)

        # Botón para generar un respaldo de las inscripciones.
        ttk.Separator(menu, orient="horizontal").pack(
            fill="x", padx=18, pady=12
        )

        tk.Button(
            menu,
            text="Restaurar respaldo",
            anchor="w",
            bg=OSCURO,
            fg="white",
            relief="flat",
            activebackground=ACENTO,
            activeforeground="white",
            padx=14,
            pady=12,
            font=("Segoe UI", 11, "bold"),
            command=self.restaurar,
        ).pack(fill="x", padx=12, pady=3)
        # Establece el resumen como vista inicial y carga los datos.
        mostrar("Resumen")
        self.refrescar()

        # Programa la primera consulta de eventos desde el hilo gráfico.
        # Conserva el identificador para cancelar la tarea al cerrar.
        self._tarea: str | None = self.root.after(500, self.sondear)

        # Asocia el cierre de la ventana con la liberación de sus recursos.
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar)

    def refrescar(self) -> None:
        """Actualiza todas las vistas de datos después de una operación."""
        for vista in (self.cursos, self.alumnos, self.inscripciones, self.reportes):
            vista.refrescar()

    def respaldar(self) -> None:

        ruta="respaldo.pkl"
        cantidad = self.controlador.respaldar(ruta)
        messagebox.showinfo(
                "Respaldo generado",
                f"Se respaldaron {cantidad} inscripciones correctamente.",
                parent=self.root,
        )

        self.estado.set("Respaldo generado correctamente")

    def restaurar(self) -> None:
        ruta = "respaldo.pkl"

        try:
            cantidad = self.controlador.restaurar(ruta)
        except (FileNotFoundError, TypeError) as e:
            messagebox.showerror(
                "Error de restauración",
                str(e),
                parent=self.root,
            )
            self.estado.set("Error al restaurar el respaldo")
            return

        messagebox.showinfo(
            "Respaldo restaurado",
            f"Se restauraron {cantidad} inscripciones correctamente.",
            parent=self.root,
        )

        self.estado.set("Respaldo restaurado correctamente")


    def sondear(self) -> None:
        """Vacía la cola cada 500 ms; ningún hilo externo toca widgets.

        Recupera los eventos pendientes mediante el controlador,
        actualiza la bitácora y refresca las vistas cuando es necesario.
        """
        try:
            # Recupera los eventos almacenados en la cola.
            eventos = self.controlador.pendientes()

            if eventos:
                # Presenta los eventos desde el hilo principal de Tkinter.
                self.eventos.recibir(eventos)

                # Muestra el último evento en la barra de estado.
                self.estado.set(eventos[-1])

                # Actualiza los datos ante posibles cambios en el sistema.
                self.refrescar()

        except Exception as error:
            # Informa del error sin interrumpir el sondeo periódico.
            self.estado.set(f"Error al actualizar: {error}")

        finally:
            # Programa la siguiente consulta incluso si ocurre un error.
            self._tarea = self.root.after(500, self.sondear)

    def cerrar(self) -> None:
        """Cancela el sondeo; el punto de entrada cierra el servicio al retornar."""

        # Cancela la tarea pendiente antes de destruir la ventana.
        if self._tarea is not None:
            self.root.after_cancel(self._tarea)
            self._tarea = None

        # Destruye los componentes gráficos y finaliza el bucle de eventos.
        self.root.destroy()

    def ejecutar(self) -> None:
        """Inicia el bucle gráfico en el hilo principal."""
        self.root.mainloop()
