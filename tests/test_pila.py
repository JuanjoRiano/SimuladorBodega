"""
test_pila.py
Pruebas unitarias para la clase Pila.
"""

import unittest
import sys
from pathlib import Path

# Agregar el directorio raíz al path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.model import Pila, Contenedor


class TestPila(unittest.TestCase):
    """
    Pruebas unitarias para la clase Pila.
    """
    
    def setUp(self):
        """
        Configuración previa a cada prueba.
        """
        self.pila = Pila(capacidad_maxima=5)
    
    def test_pila_vacia_inicial(self):
        """
        Prueba que una pila recién creada esté vacía.
        """
        self.assertTrue(self.pila.is_empty())
        self.assertEqual(self.pila.size(), 0)
    
    def test_push_elemento(self):
        """
        Prueba agregar elementos a la pila.
        """
        contenedor = Contenedor("1234")
        self.assertTrue(self.pila.push(contenedor))
        self.assertEqual(self.pila.size(), 1)
        self.assertFalse(self.pila.is_empty())
    
    def test_pop_elemento(self):
        """
        Prueba remover elementos de la pila.
        """
        contenedor = Contenedor("1234")
        self.pila.push(contenedor)
        elemento = self.pila.pop()
        self.assertEqual(elemento, contenedor)
        self.assertTrue(self.pila.is_empty())
    
    def test_peek_elemento(self):
        """
        Prueba ver el tope sin remover.
        """
        contenedor = Contenedor("1234")
        self.pila.push(contenedor)
        elemento = self.pila.peek()
        self.assertEqual(elemento, contenedor)
        self.assertEqual(self.pila.size(), 1)  # No debe remover
    
    def test_pila_llena(self):
        """
        Prueba el comportamiento cuando la pila está llena.
        """
        for i in range(5):
            self.assertTrue(self.pila.push(Contenedor(f"123{i}")))
        
        self.assertTrue(self.pila.is_full())
        self.assertFalse(self.pila.push(Contenedor("9999")))
    
    def test_pop_pila_vacia(self):
        """
        Prueba hacer pop en una pila vacía.
        """
        elemento = self.pila.pop()
        self.assertIsNone(elemento)
    
    def test_peek_pila_vacia(self):
        """
        Prueba hacer peek en una pila vacía.
        """
        elemento = self.pila.peek()
        self.assertIsNone(elemento)
    
    def test_clear_pila(self):
        """
        Prueba limpiar la pila.
        """
        self.pila.push(Contenedor("1234"))
        self.pila.push(Contenedor("5678"))
        self.pila.clear()
        self.assertTrue(self.pila.is_empty())
    
    def test_lifo_orden(self):
        """
        Prueba que se respete el orden LIFO.
        """
        c1 = Contenedor("1111")
        c2 = Contenedor("2222")
        c3 = Contenedor("3333")
        
        self.pila.push(c1)
        self.pila.push(c2)
        self.pila.push(c3)
        
        self.assertEqual(self.pila.pop(), c3)
        self.assertEqual(self.pila.pop(), c2)
        self.assertEqual(self.pila.pop(), c1)


if __name__ == "__main__":
    unittest.main()
