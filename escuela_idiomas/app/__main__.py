"""``python -m escuela_idiomas.app [ruta.db]``: crea/actualiza la base de demostración."""

import sys

from ..servicio.servicio import ServicioIdiomas
from .controlador import Controlador, poblar_demo


def main() -> None:
    """Inicializa el servicio, carga los datos de demostración
    y muestra en consola un resumen de los registros y reportes.
    """

    # Recupera la ruta proporcionada como argumento de ejecución.
    # Si no se especifica ninguna, utiliza datos.db por defecto.
    ruta = sys.argv[1] if len(sys.argv) > 1 else "datos.db"

    # Utiliza el servicio como context manager para administrar
    # la apertura y el cierre de la conexión con la base de datos.
    with ServicioIdiomas(ruta) as servicio:
        # Carga los datos de demostración mediante el servicio.
        poblar_demo(servicio)

        # Inicializa el controlador para consultar los datos
        # sin acceder directamente a los repositorios.
        c = Controlador(servicio)

        # Muestra la cantidad de registros almacenados.
        print(
            f"{len(c.cursos())} cursos, {len(c.alumnos())} alumnos, "
            f"{len(c.inscripciones())} inscripciones en {ruta}"
        )

        # Recupera y muestra los reportes generados por el sistema.
        for nombre, valor in c.reportes().items():
            print(f"{nombre}: {valor}")


# Ejecuta main() únicamente cuando el módulo se ejecuta directamente,
# evitando su ejecución automática al importarlo.
if __name__ == "__main__":
    main()
