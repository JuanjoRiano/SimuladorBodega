"""
test_recursivos.py
Pruebas unitarias para las funciones recursivas (Entrega 2).
"""

import unittest
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))

from src.model import Pila, Bodega, Contenedor


class TestRecursivosPila(unittest.TestCase):
    """
    Pruebas unitarias para métodos recursivos de la clase Pila.
    """
    
    def setUp(self):
        """Configuración previa a cada prueba."""
        self.pila = Pila(capacidad_maxima=10)
    
    def test_buscar_recursivo_encontrado(self):
        """Prueba buscar un elemento que existe."""
        c1 = Contenedor("1234")
        c2 = Contenedor("5678")
        c3 = Contenedor("9012")
        
        self.pila.push(c1)
        self.pila.push(c2)
        self.pila.push(c3)
        
        encontrado, pos = self.pila.buscar_recursivo(c2)
        self.assertTrue(encontrado)
        self.assertEqual(pos, 1)
    
    def test_buscar_recursivo_no_encontrado(self):
        """Prueba buscar un elemento que no existe."""
        self.pila.push(Contenedor("1234"))
        
        encontrado, pos = self.pila.buscar_recursivo(Contenedor("9999"))
        self.assertFalse(encontrado)
        self.assertIsNone(pos)
    
    def test_buscar_recursivo_pila_vacia(self):
        """Prueba buscar en pila vacía."""
        encontrado, pos = self.pila.buscar_recursivo(Contenedor("1234"))
        self.assertFalse(encontrado)
        self.assertIsNone(pos)
    
    def test_contar_elementos_recursivo(self):
        """Prueba contar elementos recursivamente."""
        for i in range(5):
            self.pila.push(Contenedor(f"123{i}"))
        
        self.assertEqual(self.pila.contar_elementos_recursivo(), 5)
    
    def test_contar_elementos_recursivo_vacia(self):
        """Prueba contar en pila vacía."""
        self.assertEqual(self.pila.contar_elementos_recursivo(), 0)
    
    def test_invertir_recursivo(self):
        """Prueba invertir pila recursivamente."""
        c1 = Contenedor("1111")
        c2 = Contenedor("2222")
        c3 = Contenedor("3333")
        
        self.pila.push(c1)
        self.pila.push(c2)
        self.pila.push(c3)
        
        invertida = self.pila.invertir_recursivo()
        
        self.assertEqual(invertida[0], c3)
        self.assertEqual(invertida[1], c2)
        self.assertEqual(invertida[2], c1)


class TestRecursivosBodega(unittest.TestCase):
    """
    Pruebas unitarias para métodos recursivos de la clase Bodega.
    """
    
    def setUp(self):
        """Configuración previa a cada prueba."""
        self.bodega = Bodega(ancho=5, altura=3)
    
    def test_buscar_contenedor_recursivo_encontrado(self):
        """Prueba búsqueda recursiva de contenedor existente."""
        c1 = Contenedor("1234")
        self.bodega.almacenar_contenedor(c1)
        
        encontrado, columna = self.bodega.buscar_contenedor_recursivo("1234")
        self.assertTrue(encontrado)
        self.assertEqual(columna, 0)
    
    def test_buscar_contenedor_recursivo_no_encontrado(self):
        """Prueba búsqueda recursiva de contenedor inexistente."""
        self.bodega.almacenar_contenedor(Contenedor("1234"))
        
        encontrado, columna = self.bodega.buscar_contenedor_recursivo("9999")
        self.assertFalse(encontrado)
        self.assertIsNone(columna)
    
    def test_buscar_contenedor_recursivo_bodega_vacia(self):
        """Prueba búsqueda en bodega vacía."""
        encontrado, columna = self.bodega.buscar_contenedor_recursivo("1234")
        self.assertFalse(encontrado)
        self.assertIsNone(columna)
    
    def test_contar_contenedores_recursivo(self):
        """Prueba contar contenedores recursivamente."""
        for i in range(7):
            self.bodega.almacenar_contenedor(Contenedor(f"100{i}"))
        
        total = self.bodega.contar_contenedores_recursivo()
        self.assertEqual(total, 7)
    
    def test_contar_contenedores_recursivo_vacio(self):
        """Prueba contar en bodega vacía."""
        total = self.bodega.contar_contenedores_recursivo()
        self.assertEqual(total, 0)
    
    def test_obtener_altura_maxima_recursiva(self):
        """Prueba obtener altura máxima de apilamiento."""
        for i in range(3):
            self.bodega.almacenar_contenedor(Contenedor(f"100{i}"))
        
        self.bodega.almacenar_contenedor(Contenedor("2000"))
        
        altura_max = self.bodega.obtener_altura_maxima_recursiva()
        self.assertEqual(altura_max, 3)
    
    def test_obtener_altura_maxima_recursiva_vacia(self):
        """Prueba altura máxima en bodega vacía."""
        altura_max = self.bodega.obtener_altura_maxima_recursiva()
        self.assertEqual(altura_max, 0)
    
    def test_validar_integridad_recursiva_valida(self):
        """Prueba validación de integridad correcta."""
        self.bodega.almacenar_contenedor(Contenedor("1234"))
        
        valido, mensaje = self.bodega.validar_integridad_recursiva()
        self.assertTrue(valido)
        self.assertIn("correcta", mensaje.lower())
    
    def test_listar_codigos_recursivo(self):
        """Prueba listar todos los códigos recursivamente."""
        codigos_esperados = ["1111", "2222", "3333"]
        
        for codigo in codigos_esperados:
            self.bodega.almacenar_contenedor(Contenedor(codigo))
        
        codigos = self.bodega.listar_codigos_recursivo()
        
        self.assertEqual(len(codigos), 3)
        for codigo in codigos_esperados:
            self.assertIn(codigo, codigos)
    
    def test_listar_codigos_recursivo_vacio(self):
        """Prueba listar códigos en bodega vacía."""
        codigos = self.bodega.listar_codigos_recursivo()
        self.assertEqual(len(codigos), 0)
    
    def test_busqueda_recursiva_en_ultima_columna(self):
        """Prueba que la búsqueda recursiva llegue hasta la última columna."""
        for i in range(10):
            self.bodega.almacenar_contenedor(Contenedor(f"100{i}"))
        
        encontrado, columna = self.bodega.buscar_contenedor_recursivo("1009")
        self.assertTrue(encontrado)
        self.assertIsNotNone(columna)


if __name__ == "__main__":
    unittest.main()
