"""
Módulo contenedor.py
Representa un contenedor individual en la bodega.
"""

class Contenedor:
    """
    Clase que representa un contenedor con código único de 4 dígitos.
    
    Attributes:
        codigo (str): Código único de 4 dígitos que identifica al contenedor
    """
    
    def __init__(self, codigo: str):
        """
        Inicializa un contenedor con su código único.
        
        Args:
            codigo (str): Código de 4 dígitos
            
        Raises:
            ValueError: Si el código no tiene exactamente 4 dígitos
        """
        if not self._validar_codigo(codigo):
            raise ValueError("El código debe tener exactamente 4 dígitos")
        self.codigo = codigo
    
    def _validar_codigo(self, codigo: str) -> bool:
        """
        Valida que el código tenga exactamente 4 dígitos.
        
        Args:
            codigo (str): Código a validar
            
        Returns:
            bool: True si es válido, False en caso contrario
        """
        return len(codigo) == 4 and codigo.isdigit()
    
    def __str__(self) -> str:
        """
        Representación en string del contenedor.
        
        Returns:
            str: Código del contenedor
        """
        return self.codigo
    
    def __repr__(self) -> str:
        """
        Representación formal del contenedor.
        
        Returns:
            str: Representación del objeto
        """
        return f"Contenedor('{self.codigo}')"
    
    def __eq__(self, other) -> bool:
        """
        Compara dos contenedores por su código.
        
        Args:
            other: Otro contenedor a comparar
            
        Returns:
            bool: True si tienen el mismo código
        """
        if isinstance(other, Contenedor):
            return self.codigo == other.codigo
        return False
