# src/model/hash_table.py
from __future__ import annotations
from typing import Dict, Tuple, Optional

Ubicacion = Tuple[int, int]  # (columna, nivel)

class TablaHash:
    """
    Tabla hash simple para mapear codigo -> (columna, nivel).
    Nivel: 0 es el fondo de la pila; size-1 es el tope.
    """
    def __init__(self) -> None:
        self._map: Dict[str, Ubicacion] = {}

    def limpiar(self) -> None:
        self._map.clear()

    def insertar(self, codigo: str, ubicacion: Ubicacion) -> None:
        self._map[codigo] = ubicacion

    def eliminar(self, codigo: str) -> None:
        self._map.pop(codigo, None)

    def buscar(self, codigo: str) -> Optional[Ubicacion]:
        return self._map.get(codigo)

    def contiene(self, codigo: str) -> bool:
        return codigo in self._map
