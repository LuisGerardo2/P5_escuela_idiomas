"""Etiquetas y unidades de presentación de los atributos de cursos."""


def descripcion_atributo(tipo: str, valor: str) -> str:
    return f"{valor} " + {"PRE": "horas/semana", "LIN": "sesiones", "INT": "nivel MCER"}[tipo]


def etiqueta_atributo(tipo: str) -> str:
    return {"PRE": "Horas por semana", "LIN": "Número de sesiones", "INT": "Nivel MCER"}[tipo]
