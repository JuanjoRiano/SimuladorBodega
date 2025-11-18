# tests/test_bodega.py
"""
Pruebas unitarias para búsquedas e índice hash en Bodega.
Se asume estructura de carpetas del README y clases Contenedor/Pila existentes.
"""

import unittest
from src.model.bodega import Bodega
from src.model.contenedor import Contenedor
from src.controller.bodega_controller import BodegaController, EstrategiaBusqueda


class TestBodegaBusquedas(unittest.TestCase):
    def setUp(self):
        self.bodega = Bodega(ancho=5, altura=3)

        # Insertar 5 contenedores en orden; quedarán en columnas 0..?
        for code in ("1111", "2222", "3333", "4444", "5555"):
            ok = self.bodega.almacenar(Contenedor(codigo=code))
            self.assertTrue(ok)

        # Reindex opcional (el almacenar ya mantiene el índice, pero esto asegura)
        self.bodega.reconstruir_indice()

        self.ctrl = BodegaController(self.bodega)

    def test_busqueda_hash(self):
        self.ctrl.set_estrategia(EstrategiaBusqueda.HASH)
        self.assertIsNotNone(self.ctrl.buscar("1111"))
        self.assertIsNone(self.ctrl.buscar("9999"))

    def test_busqueda_secuencial(self):
        self.ctrl.set_estrategia(EstrategiaBusqueda.SECUENCIAL)
        self.assertIsNotNone(self.ctrl.buscar("3333"))
        self.assertIsNone(self.ctrl.buscar("ABCD"))  # no existe

    def test_busqueda_aleatoria(self):
        self.ctrl.set_estrategia(EstrategiaBusqueda.ALEATORIA)
        # Probamos varias veces (orden aleatorio) para robustez
        for _ in range(5):
            self.assertIsNotNone(self.ctrl.buscar("4444"))

    def test_retiro_actualiza_indice(self):
        self.ctrl.set_estrategia(EstrategiaBusqueda.HASH)
        retirado = self.ctrl.retirar("2222")
        self.assertIsNotNone(retirado)
        # ya no debe aparecer en ninguna estrategia
        self.assertIsNone(self.ctrl.buscar("2222"))
        self.ctrl.set_estrategia(EstrategiaBusqueda.SECUENCIAL)
        self.assertIsNone(self.ctrl.buscar("2222"))

    def test_stats_basicas(self):
        s = self.ctrl.stats()
        self.assertEqual(s["ancho"], 5)
        self.assertEqual(s["altura"], 3)
        self.assertGreaterEqual(s["contenedores_totales"], 1)
        self.assertIn("ocupacion_porcentaje", s)


if __name__ == "__main__":
    unittest.main()
