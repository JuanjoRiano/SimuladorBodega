# src/controller/bodega_controller.py
from __future__ import annotations
from enum import Enum
from typing import Optional, Tuple, Set
import random

from src.model.bodega import Bodega
from src.model.contenedor import Contenedor

class EstrategiaBusqueda(Enum):
    SECUENCIAL = "secuencial"
    ALEATORIA = "aleatoria"
    HASH = "hash"

class BodegaController:
    def __init__(self, bodega: Bodega) -> None:
        self.bodega = bodega
        self.estrategia = EstrategiaBusqueda.HASH

    def set_estrategia(self, estrategia: EstrategiaBusqueda) -> None:
        self.estrategia = estrategia

    # -------- operaciones base --------
    def almacenar(self, codigo: str) -> bool:
        return self.bodega.almacenar(Contenedor(codigo=codigo))

    def retirar(self, codigo: str):
        return self.bodega.retirar(codigo)

    def buscar(self, codigo: str) -> Optional[Tuple[int, int]]:
        if self.estrategia == EstrategiaBusqueda.SECUENCIAL:
            return self.bodega.buscar_secuencial(codigo)
        elif self.estrategia == EstrategiaBusqueda.ALEATORIA:
            return self.bodega.buscar_aleatoria(codigo)
        else:
            return self.bodega.buscar_hash(codigo)

    def stats(self) -> dict:
        return self.bodega.obtener_estadisticas()

    def listar(self):
        return self.bodega.listar_todos()

    def limpiar(self) -> None:
        self.bodega.limpiar()

    # -------- llenado aleatorio --------
    def _codigos_existentes(self) -> Set[str]:
        return {c for _, _, c in self.bodega.listar_todos()}

    def _codigo_random_unico(self, usados: Set[str]) -> str:
        # 4 dígitos, cero-izq, evitando duplicados
        while True:
            code = f"{random.randint(0, 9999):04d}"
            if code not in usados:
                usados.add(code)
                return code

    def llenar_aleatorio_cantidad(self, cantidad: int) -> int:
        """Intenta almacenar 'cantidad' contenedores con códigos aleatorios."""
        cont = 0
        usados = self._codigos_existentes()
        for _ in range(max(0, cantidad)):
            ok = self.almacenar(self._codigo_random_unico(usados))
            if ok:
                cont += 1
            else:
                break
        return cont

    def llenar_aleatorio_porcentaje(self, porcentaje: float) -> int:
        """
        Llena hasta alcanzar 'porcentaje' de ocupación total (0..100),
        respetando los ya ocupados.
        """
        porcentaje = max(0.0, min(100.0, porcentaje))
        cap = self.bodega.capacidad_total()
        objetivo = int(round(cap * (porcentaje / 100.0)))
        faltan = max(0, objetivo - self.bodega.contenedores_totales())
        return self.llenar_aleatorio_cantidad(faltan)
