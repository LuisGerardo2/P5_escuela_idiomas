"""Escuela de idiomas — miniproyecto de Tecnologías de Programación (TecNM, IT Orizaba).

Paquetes: modelo, funcional, eventos, concurrencia, persistencia, servicio, app, ui.
Dependencias permitidas: ui → app → servicio → {modelo, funcional, eventos,
concurrencia, persistencia}; persistencia → modelo; modelo no depende de nadie.
"""

PROYECTO = "Escuela de idiomas"


def info() -> dict[str, str]:
    """Metadatos del proyecto mostrados por la UI y el README."""
    return {
        "nombre": "Sistema de Gestión",
        "version": "1.0.0",
        "autor": "Luis Vargas",
        "descripcion": "Sistema desarrollado en Python",
    }
