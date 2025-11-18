# src/model/bodega.py
from __future__ import annotations
from typing import List, Optional, Tuple
import random

from .contenedor import Contenedor
from .pila import Pila
from .hash_table import TablaHash

Ubicacion = Tuple[int, int]  # (columna, nivel)


class Bodega:
    def __init__(self, ancho: int, altura: int) -> None:
        if ancho <= 0 or altura <= 0:
            raise ValueError("ancho y altura deben ser > 0")
        self.ancho = ancho
        self.altura = altura
        self.columnas: List[Pila] = [Pila(altura) for _ in range(ancho)]
        self.indice = TablaHash()
        self.operaciones = 0

    # ---------------------- utilidades internas ----------------------
    def _snapshot_pila(self, pila: Pila) -> List[Contenedor]:
        if hasattr(pila, "items") and callable(getattr(pila, "items")):
            return list(pila.items())
        if hasattr(pila, "to_list") and callable(getattr(pila, "to_list")):
            return list(pila.to_list())
        for attr in ("_data", "_items", "datos", "arreglo"):
            if hasattr(pila, attr):
                return list(getattr(pila, attr))
        tmp: List[Contenedor] = []
        while not pila.is_empty():
            tmp.append(pila.pop())
        fondo_a_tope = list(reversed(tmp))
        for e in reversed(tmp):
            pila.push(e)
        return fondo_a_tope

    def _reindex_columna(self, col_idx: int) -> None:
        pila = self.columnas[col_idx]
        elementos = self._snapshot_pila(pila)
        for nivel, cont in enumerate(elementos):
            self.indice.insertar(cont.codigo, (col_idx, nivel))

    # ---------------------- API pública ----------------------
    def reconstruir_indice(self) -> None:
        self.indice.limpiar()
        for c in range(self.ancho):
            self._reindex_columna(c)

    def capacidad_total(self) -> int:
        return self.ancho * self.altura

    def contenedores_totales(self) -> int:
        return sum(col.size() for col in self.columnas)

    def obtener_estadisticas(self) -> dict:
        llenas = sum(1 for c in self.columnas if c.is_full())
        vacias = sum(1 for c in self.columnas if c.is_empty())
        parciales = self.ancho - llenas - vacias
        tot = self.contenedores_totales()
        cap = self.capacidad_total()
        return {
            "ancho": self.ancho,
            "altura": self.altura,
            "capacidad_total": cap,
            "contenedores_totales": tot,
            "ocupacion_porcentaje": (tot / cap) * 100.0 if cap else 0.0,
            "columnas_llenas": llenas,
            "columnas_vacias": vacias,
            "columnas_parciales": parciales,
            "operaciones": self.operaciones,
        }

    def limpiar(self) -> None:
        """Vacía toda la bodega."""
        for pila in self.columnas:
            while not pila.is_empty():
                pila.pop()
        self.indice.limpiar()
        self.operaciones += 1

    def listar_todos(self) -> List[Tuple[int, int, str]]:
        """[(col, nivel, codigo)] fondo->tope por columna."""
        out: List[Tuple[int, int, str]] = []
        for col_idx, pila in enumerate(self.columnas):
            for nivel, cont in enumerate(self._snapshot_pila(pila)):
                out.append((col_idx, nivel, cont.codigo))
        return out

    # ---------------------- almacenar / retirar ----------------------
    def almacenar(self, contenedor: Contenedor) -> bool:
        for col_idx, pila in enumerate(self.columnas):
            if not pila.is_full():
                pila.push(contenedor)
                nivel = pila.size() - 1
                self.indice.insertar(contenedor.codigo, (col_idx, nivel))
                self.operaciones += 1
                return True
        return False

    def retirar(self, codigo: str) -> Optional[Contenedor]:
        pos = self.buscar_hash(codigo) or self.buscar_secuencial(codigo)
        if pos is None:
            return None
        col_idx, nivel_obj = pos
        pila = self.columnas[col_idx]

        temp: List[Contenedor] = []
        pops_superiores = pila.size() - 1 - nivel_obj
        for _ in range(pops_superiores):
            temp.append(pila.pop())

        objetivo = pila.pop()
        self.indice.eliminar(codigo)

        while temp:
            pila.push(temp.pop())

        self._reindex_columna(col_idx)
        self.operaciones += 1
        return objetivo

    # ---------------------- estrategias de búsqueda ----------------------
    def buscar_secuencial(self, codigo: str) -> Optional[Ubicacion]:
        for col_idx, pila in enumerate(self.columnas):
            for nivel, cont in enumerate(self._snapshot_pila(pila)):
                if cont.codigo == codigo:
                    return (col_idx, nivel)
        return None

    def buscar_aleatoria(self, codigo: str) -> Optional[Ubicacion]:
        indices = list(range(self.ancho))
        random.shuffle(indices)
        for col_idx in indices:
            for nivel, cont in enumerate(self._snapshot_pila(self.columnas[col_idx])):
                if cont.codigo == codigo:
                    return (col_idx, nivel)
        return None

    def buscar_hash(self, codigo: str) -> Optional[Ubicacion]:
        return self.indice.buscar(codigo)
