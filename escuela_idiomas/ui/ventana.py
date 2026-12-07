"""Ventana principal: composición de vistas y ciclo de eventos de Tkinter."""

import tkinter as tk
from tkinter import ttk

from ..app.controlador import Controlador
from .alumnos import VistaAlumnos
from .cursos import VistaCursos
from .eventos import VistaEventos
from .inscripciones import VistaInscripciones
from .reportes import VistaReportes


class Ventana:
    """Recibe el controlador por inyección; no crea servicios ni conexiones."""

    def __init__(self, controlador: Controlador, demostracion: bool = False) -> None:
        self.controlador = controlador
        self.root = tk.Tk()
        self.root.title("Escuela de idiomas | Gestión académica")
        self.root.geometry("1050x790")
        self.root.minsize(850, 690)
        from .tema import ACENTO, FONDO, OSCURO, configurar

        configurar(self.root)
        self.root.configure(bg=FONDO)
        self.estado = tk.StringVar(master=self.root, value="Listo · monitor activo")
        ttk.Label(self.root, textvariable=self.estado, padding=8).pack(side="bottom", fill="x")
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
        tk.Label(
            menu,
            text="BD: " + ("datos_demo_monitor.db" if demostracion else "datos.db"),
            bg=OSCURO,
            fg="#a5b4c8",
        ).pack(side="bottom", pady=15)
        cuerpo = ttk.Frame(self.root, padding=16)
        cuerpo.pack(side="left", fill="both", expand=True)
        self.titulo = ttk.Label(cuerpo, font=("Segoe UI", 23, "bold"))
        self.titulo.pack(anchor="w", pady=(0, 12))
        panel = ttk.Frame(cuerpo)
        panel.pack(fill="both", expand=True)
        self.cursos = VistaCursos(panel, controlador, self.refrescar)
        self.alumnos = VistaAlumnos(panel, controlador, self.refrescar)
        self.inscripciones = VistaInscripciones(panel, controlador, self.refrescar)
        self.reportes = VistaReportes(panel, controlador)
        self.eventos = VistaEventos(panel, controlador, self.refrescar)
        self.vistas = {
            "Resumen": self.reportes,
            "Cursos": self.cursos,
            "Alumnos": self.alumnos,
            "Inscripciones": self.inscripciones,
            "Monitor y eventos": self.eventos,
        }
        self.botones = {}

        def mostrar(nombre):
            for vista in self.vistas.values():
                vista.pack_forget()
            self.vistas[nombre].pack(fill="both", expand=True)
            self.titulo.configure(text=nombre)
            for clave, boton in self.botones.items():
                boton.configure(bg=ACENTO if clave == nombre else OSCURO)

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
                command=lambda n=nombre: mostrar(n),
            )
            boton.pack(fill="x", padx=12, pady=3)
            self.botones[nombre] = boton
        mostrar("Resumen")
        self.refrescar()
        self._tarea: str | None = self.root.after(500, self.sondear)
        self.root.protocol("WM_DELETE_WINDOW", self.cerrar)

    def refrescar(self) -> None:
        """Actualiza todas las vistas de datos después de una operación."""
        for vista in (self.cursos, self.alumnos, self.inscripciones, self.reportes):
            vista.refrescar()

    def sondear(self) -> None:
        """Vacía la cola cada 500 ms; ningún hilo externo toca widgets."""
        try:
            eventos = self.controlador.pendientes()
            if eventos:
                self.eventos.recibir(eventos)
                self.estado.set(eventos[-1])
                self.refrescar()
        except Exception as error:
            self.estado.set(f"Error al actualizar: {error}")
        finally:
            self._tarea = self.root.after(500, self.sondear)

    def cerrar(self) -> None:
        """Cancela el sondeo; el punto de entrada cierra el servicio al retornar."""
        if self._tarea is not None:
            self.root.after_cancel(self._tarea)
            self._tarea = None
        self.root.destroy()

    def ejecutar(self) -> None:
        """Inicia el bucle gráfico en el hilo principal."""
        self.root.mainloop()
