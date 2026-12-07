"""E14. Respaldo complementario con ``pickle``.

Referencias: persistencia02.py y persistencia03.py. Investigación del
estudiante: ``__getstate__``/``__setstate__`` (necesarios porque un
``threading.Lock`` no es serializable).
"""

import pickle
from pathlib import Path

from ..modelo.transaccion import Inscripcion


def respaldar(ruta: str | Path, inscripciones: list[Inscripcion]) -> int:
    """Serializa la lista completa; devuelve cuántas se guardaron.

    Almacena las inscripciones en un archivo binario mediante pickle,
    conservando sus atributos y las referencias entre objetos.
    """
    # HECHO TODO E14: implementar `respaldar`

    # Abre el archivo en modo de escritura binaria y garantiza
    # su cierre al finalizar la operación.
    with Path(ruta).open("wb") as f:
        pickle.dump(inscripciones, f)

    return len(inscripciones)


def restaurar(ruta: str | Path) -> list[Inscripcion]:
    """Lee un respaldo previo.

    Deserializa los objetos almacenados y comprueba que el contenido
    corresponda a una lista de inscripciones.

    Raises:
        FileNotFoundError: si el archivo de respaldo no existe.
        TypeError: si el contenido no es una lista de Inscripcion.
    """
    # HECHO TODO E14: implementar `restaurar`

    # Comprueba que el archivo de respaldo exista.
    if not Path(ruta).exists():
        raise FileNotFoundError("El archivo de respaldo no existe")

    # Abre el archivo en modo de lectura binaria y recupera los objetos.
    with Path(ruta).open("rb") as f:
        datos = pickle.load(f)

    # Valida tanto el tipo de la colección como el de sus elementos.
    if not isinstance(datos, list) or not all(isinstance(t, Inscripcion) for t in datos):
        raise TypeError("Respaldo inválido")

    return list(datos)
