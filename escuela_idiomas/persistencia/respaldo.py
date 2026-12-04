"""E14. Respaldo complementario con ``pickle``.

Referencias: persistencia02.py y persistencia03.py. Investigación del
estudiante: ``__getstate__``/``__setstate__`` (necesarios porque un
``threading.Lock`` no es serializable).
"""

import pickle
from pathlib import Path

from ..modelo.transaccion import Inscripcion


def respaldar(ruta: str | Path, inscripciones: list[Inscripcion]) -> int:
    """Serializa la lista completa; devuelve cuántas se guardaron."""
    #HECHO TODO E14: implementar `respaldar`
    with Path(ruta).open("wb") as f:
        pickle.dump(inscripciones, f)
    return len(inscripciones)



def restaurar(ruta: str | Path) -> list[Inscripcion]:
    """Lee un respaldo previo.

    Raises:
        TypeError: si el contenido no es una lista de Inscripcion.
    """
    # TODO E14: implementar `restaurar`
    with Path(ruta).open("rb") as f:
        datos = pickle.load(f)
    if not isinstance(datos, list) or not all(isinstance(t, Inscripcion) for t in datos):
        raise TypeError("Respaldo inválido")
    return list(datos)
