"""Etiquetas y unidades de presentación de los atributos de cursos."""


def descripcion_atributo(tipo: str, valor: str) -> str:
    """Devuelve el valor del atributo acompañado de su unidad,
    según el tipo de curso, para mostrarlo en la interfaz.
    """
    return (
        f"{valor} "
        + {
            "PRE": "horas/semana",
            "LIN": "sesiones",
            "INT": "nivel MCER",
        }[tipo]
    )


def etiqueta_atributo(tipo: str) -> str:
    """Devuelve el nombre descriptivo del atributo correspondiente
    al tipo de curso para utilizarlo como etiqueta del formulario.
    """
    return {
        "PRE": "Horas por semana",
        "LIN": "Número de sesiones",
        "INT": "Nivel MCER",
    }[tipo]
