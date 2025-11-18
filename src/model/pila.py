"""
Módulo pila.py
Implementa la estructura de datos Pila (Stack) usando principio LIFO.
"""

from typing import Any, Optional, List, Tuple


class Pila:
    """
    Implementación de una Pila (Stack) con principio LIFO (Last In, First Out).
    
    Attributes:
        _items (List): Lista interna que almacena los elementos
        _capacidad_maxima (int): Capacidad máxima de la pila
    """
    
    def __init__(self, capacidad_maxima: int = None):
        """
        Inicializa una pila vacía.
        
        Args:
            capacidad_maxima (int, optional): Capacidad máxima de la pila. 
                                              None para capacidad ilimitada.
        """
        self._items: List[Any] = []
        self._capacidad_maxima = capacidad_maxima
    
    def push(self, item: Any) -> bool:
        """
        Agrega un elemento al tope de la pila.
        
        Args:
            item: Elemento a agregar
            
        Returns:
            bool: True si se agregó exitosamente, False si la pila está llena
        """
        if self.is_full():
            return False
        self._items.append(item)
        return True
    
    def pop(self) -> Optional[Any]:
        """
        Remueve y retorna el elemento del tope de la pila.
        
        Returns:
            Optional[Any]: Elemento del tope, o None si la pila está vacía
        """
        if self.is_empty():
            return None
        return self._items.pop()
    
    def peek(self) -> Optional[Any]:
        """
        Retorna el elemento del tope sin removerlo.
        
        Returns:
            Optional[Any]: Elemento del tope, o None si la pila está vacía
        """
        if self.is_empty():
            return None
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """
        Verifica si la pila está vacía.
        
        Returns:
            bool: True si está vacía, False en caso contrario
        """
        return len(self._items) == 0
    
    def is_full(self) -> bool:
        """
        Verifica si la pila está llena.
        
        Returns:
            bool: True si está llena, False en caso contrario
        """
        if self._capacidad_maxima is None:
            return False
        return len(self._items) >= self._capacidad_maxima
    
    def size(self) -> int:
        """
        Retorna el número de elementos en la pila.
        
        Returns:
            int: Cantidad de elementos
        """
        return len(self._items)
    
    def clear(self) -> None:
        """
        Vacía completamente la pila.
        """
        self._items.clear()
    
    def get_items(self) -> List[Any]:
        """
        Retorna una copia de todos los elementos en la pila.
        
        Returns:
            List: Copia de los elementos (de abajo hacia arriba)
        """
        return self._items.copy()
    
    def __str__(self) -> str:
        """
        Representación en string de la pila.
        
        Returns:
            str: Representación visual de la pila
        """
        if self.is_empty():
            return "Pila vacía []"
        return f"Pila [<- {' <- '.join(str(item) for item in self._items)}]"
    
    def __repr__(self) -> str:
        """
        Representación formal de la pila.
        
        Returns:
            str: Representación del objeto
        """
        return f"Pila(size={self.size()}, capacidad={self._capacidad_maxima})"
    
    def __len__(self) -> int:
        """
        Permite usar len() con la pila.
        
        Returns:
            int: Cantidad de elementos
        """
        return self.size()
    
    # METODOS RECURSIVOS (Entrega 2)
    
    def buscar_recursivo(self, valor: Any, index: int = 0) -> Tuple[bool, Optional[int]]:
        """
        Busca un valor en la pila recursivamente.
        
        Caso base: Llegamos al final de la pila o encontramos el valor.
        Caso recursivo: Comparar con elemento actual y continuar.
        
        Args:
            valor: Valor a buscar
            index (int): Índice actual en la búsqueda
            
        Returns:
            Tuple[bool, Optional[int]]: (encontrado, posición)
        """
        if index >= len(self._items):
            return False, None
        
        if self._items[index] == valor:
            return True, index
        
        return self.buscar_recursivo(valor, index + 1)
    
    def contar_elementos_recursivo(self, index: int = 0) -> int:
        """
        Cuenta elementos recursivamente.
        
        Caso base: Llegamos al final de la lista.
        Caso recursivo: 1 + contar resto.
        
        Args:
            index (int): Índice actual
            
        Returns:
            int: Cantidad de elementos
        """
        if index >= len(self._items):
            return 0
        
        return 1 + self.contar_elementos_recursivo(index + 1)
    
    def invertir_recursivo(self, items: Optional[List[Any]] = None) -> List[Any]:
        """
        Invierte la pila recursivamente.
        
        Caso base: Lista vacía.
        Caso recursivo: Último elemento + invertir resto.
        
        Args:
            items (Optional[List[Any]]): Lista a invertir
            
        Returns:
            List[Any]: Lista invertida
        """
        if items is None:
            items = self._items.copy()
        
        if len(items) == 0:
            return []
        
        return [items[-1]] + self.invertir_recursivo(items[:-1])
    
    def suma_elementos_recursiva(self, index: int = 0) -> int:
        """
        Suma elementos numéricos recursivamente (si aplica).
        
        Útil para pilas que contengan números.
        Caso base: Llegamos al final.
        Caso recursivo: Elemento actual + suma del resto.
        
        Args:
            index (int): Índice actual
            
        Returns:
            int: Suma de elementos (0 si no son numéricos)
        """
        if index >= len(self._items):
            return 0
        
        try:
            valor = int(self._items[index]) if not isinstance(self._items[index], int) else self._items[index]
            return valor + self.suma_elementos_recursiva(index + 1)
        except (ValueError, TypeError, AttributeError):
            return self.suma_elementos_recursiva(index + 1)
