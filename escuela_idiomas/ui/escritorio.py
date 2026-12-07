"""Composición de la aplicación de escritorio; administra el ciclo del servicio."""

import argparse
from datetime import date

from escuela_idiomas.app.controlador import Controlador, poblar_demo, reloj_demo
from escuela_idiomas.servicio.servicio import ServicioIdiomas


def main() -> None:
    """Abre datos.db automáticamente y detiene el monitor al cerrar la UI.

    Configura el modo de ejecución, inicializa los datos, construye
    la interfaz gráfica y administra el ciclo de vida del servicio.
    """

    # Configura los argumentos disponibles desde la terminal.
    parser = argparse.ArgumentParser(description="Escuela de idiomas")
    parser.add_argument(
        "--demo-monitor", action="store_true", help="Usa datos_demo_monitor.db y un reloj adelantado"
    )
    args = parser.parse_args()

    # Utiliza una base de datos independiente para las pruebas del monitor,
    # evitando modificar los registros de la base de datos habitual.

    ruta = "datos_demo_monitor.db" if args.demo_monitor else "datos.db"
    #"prueba_vacia.db"



    # Importación local: el controlador no depende de Tkinter.
    from ..ui.ventana import Ventana

    # Sembrar con fecha real antes de adelantar el reloj de demostración.
    #with ServicioIdiomas(ruta) as servicio:
        #poblar_demo(servicio)

    # Inicializa el servicio con el reloj correspondiente al modo de ejecución.
    # El context manager administra la conexión y la detención del monitor.
    with ServicioIdiomas(ruta, reloj=reloj_demo if args.demo_monitor else date.today) as servicio:
        # Crea el controlador e inyecta su referencia en la ventana principal.
        controlador = Controlador(servicio)
        ventana = Ventana(controlador, demostracion=args.demo_monitor)

        # Inicia el hilo encargado de revisar las inscripciones cada dos segundos.
        servicio.iniciar_monitor(periodo=2.0)

        # Inicia el ciclo de eventos de la interfaz gráfica.
        ventana.ejecutar()


# Establece el punto de entrada de la aplicación de escritorio.
if __name__ == "__main__":
    main()
