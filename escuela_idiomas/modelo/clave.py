"""E03. Identidad de los objetos: claves ``PPP-0000``.

Referencias: construccion03.py (contador como atributo de clase),
construccion09.py (@classmethod / @staticmethod), thread07.py (sincronización).
"""

import re
import threading
from typing import ClassVar


class Clave:
    """Generador y validador de claves con prefijo de 3 letras y 4 dígitos."""

    _contadores: ClassVar[dict[str, int]] = {}
    _candado: ClassVar[threading.Lock] = threading.Lock()

    @staticmethod
    def es_valida(texto: str) -> bool:
        """``True`` si ``texto`` tiene la forma ``ABC-0001``."""
        patron = r"[A-Z]{3}-[0-9]{4}"
        # HECHO TODO E03: implementar `Clave.es_valida`
        return re.fullmatch(patron, texto) is not None

    @classmethod
    def siguiente(cls, prefijo: str) -> str:
        """Devuelve la siguiente clave del prefijo; segura entre hilos.
        Raises:
            ValueError: si el prefijo no son 3 letras mayúsculas.
        """
        # HECHO TODO E03: implementar `Clave.siguiente`
        if re.fullmatch(r"[A-Z]{3}", prefijo) is None:
            raise ValueError("El prefijo debe contener exactamente 3 letras mayúsculas")
        with cls._candado:
            numero = cls._contadores.get(prefijo, 0) + 1
            if numero > 9999:
                raise ValueError("Se agotaron las claves para este prefijo")

            cls._contadores[prefijo] = numero
            return f"{prefijo}-{numero:04d}"

    @classmethod
    def registrar(cls, clave: str) -> None:
        """Informa una clave existente (p. ej. leída de SQLite) para no repetirla."""
        # HECHO TODO E03: implementar `Clave.registrar`
        if not cls.es_valida(clave):
            raise ValueError("La clave no tiene un formato válido")

        prefijo, numero_str = clave.split("-")
        numero = int(numero_str)

        with cls._candado:
            actual = cls._contadores.get(prefijo, 0)
            cls._contadores[prefijo] = max(actual, numero)

    @classmethod
    def reiniciar(cls) -> None:
        """Reinicia todos los contadores (uso en pruebas)."""
        with cls._candado:
            cls._contadores.clear()
