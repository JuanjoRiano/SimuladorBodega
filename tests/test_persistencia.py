"""
test_persistencia.py
Pruebas unitarias para persistencia y manejo de errores (Entrega 3).
"""

import unittest
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.dao import BodegaDAO
from src.controller import BodegaController
from src.model import Contenedor


class TestPersistencia(unittest.TestCase):
    """
    Pruebas para persistencia de datos.
    """
    
    def setUp(self):
        """Configuración previa a cada prueba."""
        self.archivo_prueba = "test_bodega.json"
        self.dao = BodegaDAO(self.archivo_prueba)
        self.controller = BodegaController(ancho=5, altura=3)
    
    def tearDown(self):
        """Limpieza después de cada prueba."""
        archivo = Path(self.archivo_prueba)
        if archivo.exists():
            archivo.unlink()
        
        # Limpiar respaldos
        respaldos_dir = Path("respaldos")
        if respaldos_dir.exists():
            for backup in respaldos_dir.glob("*.json"):
                backup.unlink()
    
    def test_guardar_estado_vacio(self):
        """Prueba guardar estado de bodega vacía."""
        estado = {
            "ancho": 5,
            "altura": 3,
            "columnas": [[] for _ in range(5)]
        }
        
        resultado = self.dao.guardar_estado(estado)
        self.assertTrue(resultado)
        self.assertTrue(Path(self.archivo_prueba).exists())
    
    def test_cargar_estado_existente(self):
        """Prueba cargar un estado guardado."""
        # Preparar estado
        estado = {
            "ancho": 5,
            "altura": 3,
            "columnas": [["1234", "5678"], [], ["9012"], [], []]
        }
        
        self.dao.guardar_estado(estado)
        
        # Cargar
        estado_cargado = self.dao.cargar_estado()
        
        self.assertIsNotNone(estado_cargado)
        self.assertEqual(estado_cargado["ancho"], 5)
        self.assertEqual(len(estado_cargado["columnas"][0]), 2)
    
    def test_cargar_estado_inexistente(self):
        """Prueba cargar cuando no existe archivo."""
        resultado = self.dao.cargar_estado()
        self.assertIsNone(resultado)
    
    def test_validar_estructura_correcta(self):
        """Prueba validación de estructura correcta."""
        estado = {
            "ancho": 3,
            "altura": 2,
            "columnas": [["1234"], ["5678"], []]
        }
        
        resultado = self.dao._validar_estructura(estado)
        self.assertTrue(resultado)
    
    def test_validar_estructura_incorrecta_sin_campo(self):
        """Prueba validación con estructura incompleta."""
        estado = {
            "ancho": 3,
            "columnas": [[], [], []]
        }
        
        resultado = self.dao._validar_estructura(estado)
        self.assertFalse(resultado)
    
    def test_validar_estructura_codigo_invalido(self):
        """Prueba validación con código inválido."""
        estado = {
            "ancho": 2,
            "altura": 2,
            "columnas": [["12"], ["5678"]]  # "12" tiene solo 2 dígitos
        }
        
        resultado = self.dao._validar_estructura(estado)
        self.assertFalse(resultado)
    
    def test_persistencia_con_controller(self):
        """Prueba persistencia a través del controlador."""
        # Agregar contenedores
        self.controller.almacenar_contenedor("1111")
        self.controller.almacenar_contenedor("2222")
        
        # Guardar
        exito, _ = self.controller.guardar_estado()
        self.assertTrue(exito)
        
        # Limpiar
        self.controller.limpiar_bodega()
        self.assertEqual(self.controller.bodega._contenedores_totales, 0)
        
        # Cargar
        exito, _ = self.controller.cargar_estado()
        self.assertTrue(exito)
        self.assertEqual(self.controller.bodega._contenedores_totales, 2)
    
    def test_archivo_json_corrupto(self):
        """Prueba manejo de archivo JSON corrupto."""
        # Eliminar respaldos si existen
        respaldos_dir = Path("respaldos")
        if respaldos_dir.exists():
            for backup in respaldos_dir.glob("*.json"):
                backup.unlink()
        
        # Escribir JSON inválido
        with open(self.archivo_prueba, 'w') as f:
            f.write("{ invalid json ")
        
        resultado = self.dao.cargar_estado()
        # Como no hay respaldos, debe retornar None
        self.assertIsNone(resultado)
    
    def test_crear_respaldo(self):
        """Prueba creación de respaldo."""
        # Crear archivo inicial
        estado = {
            "ancho": 2,
            "altura": 2,
            "columnas": [["1234"], []]
        }
        self.dao.guardar_estado(estado)
        
        # Guardar nuevo estado (debe crear respaldo)
        estado["columnas"][1] = ["5678"]
        self.dao.guardar_estado(estado)
        
        # Verificar que existe respaldo
        respaldos = list(Path("respaldos").glob("bodega_backup_*.json"))
        self.assertGreater(len(respaldos), 0)


class TestManejoErrores(unittest.TestCase):
    """
    Pruebas para manejo de errores.
    """
    
    def setUp(self):
        """Configuración previa."""
        self.controller = BodegaController(ancho=3, altura=2)
    
    def test_almacenar_codigo_invalido(self):
        """Prueba almacenar con código inválido."""
        exito, mensaje, _ = self.controller.almacenar_contenedor("123")
        self.assertFalse(exito)
        self.assertIn("4 dígitos", mensaje.lower())
    
    def test_almacenar_codigo_no_numerico(self):
        """Prueba almacenar con código no numérico."""
        exito, mensaje, _ = self.controller.almacenar_contenedor("abcd")
        self.assertFalse(exito)
    
    def test_almacenar_duplicado(self):
        """Prueba almacenar código duplicado."""
        self.controller.almacenar_contenedor("1234")
        exito, mensaje, _ = self.controller.almacenar_contenedor("1234")
        
        self.assertFalse(exito)
        self.assertIn("existe", mensaje.lower())
    
    def test_retirar_inexistente(self):
        """Prueba retirar contenedor inexistente."""
        exito, mensaje, _, _ = self.controller.retirar_contenedor("9999")
        
        self.assertFalse(exito)
        self.assertIn("no existe", mensaje.lower())
    
    def test_bodega_llena(self):
        """Prueba llenar bodega completamente."""
        capacidad = 3 * 2  # ancho * altura
        
        # Llenar bodega
        for i in range(capacidad):
            self.controller.almacenar_contenedor(f"{i:04d}")
        
        # Intentar agregar uno más
        exito, mensaje, _ = self.controller.almacenar_contenedor("9999")
        
        self.assertFalse(exito)
        self.assertIn("llena", mensaje.lower())
    
    def test_cargar_estado_con_dimensiones_diferentes(self):
        """Prueba cargar estado con dimensiones diferentes."""
        # Crear y guardar estado pequeño
        controller_pequeno = BodegaController(ancho=2, altura=2)
        controller_pequeno.almacenar_contenedor("1234")
        exito, _ = controller_pequeno.guardar_estado()
        self.assertTrue(exito)
        
        # Cargar en bodega más grande
        controller_grande = BodegaController(ancho=5, altura=5)
        exito, _ = controller_grande.cargar_estado()
        self.assertTrue(exito)
        
        # Verificar que el contenedor está presente
        encontrado, _ = controller_grande.buscar_contenedor("1234")
        self.assertTrue(encontrado)


class TestValidaciones(unittest.TestCase):
    """
    Pruebas para validaciones.
    """
    
    def test_codigo_4_digitos(self):
        """Prueba validación de código de 4 dígitos."""
        # Válido
        try:
            c = Contenedor("1234")
            self.assertEqual(c.codigo, "1234")
        except ValueError:
            self.fail("Código válido rechazado")
        
        # Inválidos
        with self.assertRaises(ValueError):
            Contenedor("123")  # Muy corto
        
        with self.assertRaises(ValueError):
            Contenedor("12345")  # Muy largo
        
        with self.assertRaises(ValueError):
            Contenedor("abcd")  # No numérico
    
    def test_validacion_integridad_bodega(self):
        """Prueba validación de integridad recursiva."""
        controller = BodegaController(ancho=3, altura=3)
        controller.almacenar_contenedor("1111")
        
        valido, mensaje = controller.validar_integridad()
        self.assertTrue(valido)
        self.assertIn("correcta", mensaje.lower())


if __name__ == "__main__":
    unittest.main()
