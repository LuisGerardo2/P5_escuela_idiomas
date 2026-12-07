"""Composición de la aplicación de escritorio; administra el ciclo del servicio."""
import argparse
from datetime import date

from escuela_idiomas.servicio.servicio import ServicioIdiomas
from escuela_idiomas.app.controlador import Controlador, poblar_demo, reloj_demo


def main() -> None:
    """Abre datos.db automáticamente y detiene el monitor al cerrar la UI."""
    parser = argparse.ArgumentParser(description="Escuela de idiomas")
    parser.add_argument("--demo-monitor", action="store_true",
                        help="Usa datos_demo_monitor.db y un reloj adelantado")
    args = parser.parse_args()
    ruta = "datos_demo_monitor.db" if args.demo_monitor else "datos.db"
    # Importación local: el controlador no depende de Tkinter.
    from ..ui.ventana import Ventana

    # Sembrar con fecha real antes de adelantar el reloj de demostración.
    with ServicioIdiomas(ruta) as servicio:
        poblar_demo(servicio)
    with ServicioIdiomas(ruta, reloj=reloj_demo if args.demo_monitor else date.today) as servicio:
        controlador = Controlador(servicio)
        ventana = Ventana(controlador, demostracion=args.demo_monitor)
        servicio.iniciar_monitor(periodo=2.0)
        ventana.ejecutar()


if __name__ == "__main__":
    main()
