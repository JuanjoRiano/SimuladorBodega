"""
Módulo bodega_dao.py
Implementa el patrón DAO para persistencia de datos de la bodega.
"""

import json
import logging
from typing import Dict, List, Optional
from pathlib import Path
from datetime import datetime


# Configurar logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class BodegaDAO:
    """
    Data Access Object para la bodega.
    
    Maneja la persistencia de datos en formato JSON con manejo robusto de errores.
    
    Attributes:
        archivo_datos (Path): Ruta al archivo de datos
        directorio_respaldos (Path): Directorio para respaldos
    """
    
    def __init__(self, archivo: str = "bodega_data.json"):
        """
        Inicializa el DAO con la ruta del archivo de datos.
        
        Args:
            archivo (str): Nombre del archivo de datos
        """
        self.archivo_datos = Path(archivo)
        self.directorio_respaldos = Path("respaldos")
        
        # Crear directorio de respaldos si no existe
        try:
            self.directorio_respaldos.mkdir(exist_ok=True)
            logger.info(f"Directorio de respaldos verificado: {self.directorio_respaldos}")
        except Exception as e:
            logger.error(f"Error al crear directorio de respaldos: {e}")
    
    def guardar_estado(self, datos_bodega: Dict) -> bool:
        """
        Guarda el estado de la bodega en formato JSON.
        
        Args:
            datos_bodega (Dict): Diccionario con el estado de la bodega
                Formato esperado:
                {
                    "ancho": int,
                    "altura": int,
                    "columnas": [[codigo1, codigo2, ...], ...],
                    "metadata": {
                        "fecha": str,
                        "version": str
                    }
                }
        
        Returns:
            bool: True si se guardó exitosamente, False en caso contrario
        """
        try:
            # Validar datos antes de guardar
            if not self._validar_estructura(datos_bodega):
                logger.error("Estructura de datos inválida")
                return False
            
            # Agregar metadata
            datos_bodega["metadata"] = {
                "fecha": datetime.now().isoformat(),
                "version": "3.0"
            }
            
            # Crear respaldo si existe archivo previo
            if self.archivo_datos.exists():
                self._crear_respaldo()
            
            # Guardar archivo
            with open(self.archivo_datos, 'w', encoding='utf-8') as archivo:
                json.dump(datos_bodega, archivo, indent=4, ensure_ascii=False)
            
            logger.info(f"Estado guardado exitosamente en {self.archivo_datos}")
            return True
            
        except PermissionError as e:
            logger.error(f"Error de permisos al guardar: {e}")
            return False
        except IOError as e:
            logger.error(f"Error de entrada/salida al guardar: {e}")
            return False
        except Exception as e:
            logger.error(f"Error inesperado al guardar datos: {e}")
            return False
    
    def cargar_estado(self) -> Optional[Dict]:
        """
        Carga el estado de la bodega desde el archivo JSON.
        
        Returns:
            Optional[Dict]: Diccionario con el estado o None si hay error
        """
        if not self.archivo_datos.exists():
            logger.warning(f"Archivo {self.archivo_datos} no existe")
            return None
        
        try:
            with open(self.archivo_datos, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
            
            # Validar estructura
            if not self._validar_estructura(datos):
                logger.error("Estructura de datos cargada es inválida")
                return None
            
            logger.info(f"Estado cargado exitosamente desde {self.archivo_datos}")
            return datos
            
        except json.JSONDecodeError as e:
            logger.error(f"Error al decodificar JSON: {e}")
            # Intentar cargar desde respaldo
            return self._intentar_cargar_respaldo()
        except PermissionError as e:
            logger.error(f"Error de permisos al cargar: {e}")
            return None
        except IOError as e:
            logger.error(f"Error de entrada/salida al cargar: {e}")
            return None
        except Exception as e:
            logger.error(f"Error inesperado al cargar datos: {e}")
            return None
    
    def eliminar_estado(self) -> bool:
        """
        Elimina el archivo de estado guardado.
        
        Returns:
            bool: True si se eliminó exitosamente
        """
        try:
            if self.archivo_datos.exists():
                # Crear respaldo antes de eliminar
                self._crear_respaldo()
                self.archivo_datos.unlink()
                logger.info(f"Estado eliminado: {self.archivo_datos}")
            return True
        except PermissionError as e:
            logger.error(f"Error de permisos al eliminar: {e}")
            return False
        except Exception as e:
            logger.error(f"Error al eliminar datos: {e}")
            return False
    
    def existe_estado_guardado(self) -> bool:
        """
        Verifica si existe un estado guardado previamente.
        
        Returns:
            bool: True si existe el archivo, False en caso contrario
        """
        return self.archivo_datos.exists() and self.archivo_datos.stat().st_size > 0
    
    def _validar_estructura(self, datos: Dict) -> bool:
        """
        Valida que la estructura de datos sea correcta.
        
        Args:
            datos (Dict): Datos a validar
            
        Returns:
            bool: True si la estructura es válida
        """
        try:
            # Verificar campos requeridos
            if not isinstance(datos, dict):
                return False
            
            if "ancho" not in datos or "altura" not in datos or "columnas" not in datos:
                return False
            
            # Validar tipos
            if not isinstance(datos["ancho"], int) or not isinstance(datos["altura"], int):
                return False
            
            if not isinstance(datos["columnas"], list):
                return False
            
            # Validar que cada columna sea una lista
            for columna in datos["columnas"]:
                if not isinstance(columna, list):
                    return False
                # Validar que cada código sea string de 4 dígitos
                for codigo in columna:
                    if not isinstance(codigo, str) or len(codigo) != 4 or not codigo.isdigit():
                        return False
            
            # Validar dimensiones
            if len(datos["columnas"]) != datos["ancho"]:
                return False
            
            for columna in datos["columnas"]:
                if len(columna) > datos["altura"]:
                    return False
            
            return True
            
        except Exception as e:
            logger.error(f"Error en validación de estructura: {e}")
            return False
    
    def _crear_respaldo(self) -> bool:
        """
        Crea un respaldo del archivo actual.
        
        Returns:
            bool: True si se creó exitosamente
        """
        try:
            if not self.archivo_datos.exists():
                return False
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            archivo_respaldo = self.directorio_respaldos / f"bodega_backup_{timestamp}.json"
            
            # Copiar archivo
            import shutil
            shutil.copy2(self.archivo_datos, archivo_respaldo)
            
            logger.info(f"Respaldo creado: {archivo_respaldo}")
            
            # Limpiar respaldos antiguos (mantener solo últimos 5)
            self._limpiar_respaldos_antiguos()
            
            return True
            
        except Exception as e:
            logger.error(f"Error al crear respaldo: {e}")
            return False
    
    def _limpiar_respaldos_antiguos(self, max_respaldos: int = 5) -> None:
        """
        Elimina respaldos antiguos, manteniendo solo los más recientes.
        
        Args:
            max_respaldos (int): Número máximo de respaldos a mantener
        """
        try:
            respaldos = sorted(
                self.directorio_respaldos.glob("bodega_backup_*.json"),
                key=lambda p: p.stat().st_mtime,
                reverse=True
            )
            
            # Eliminar respaldos excedentes
            for respaldo in respaldos[max_respaldos:]:
                respaldo.unlink()
                logger.info(f"Respaldo antiguo eliminado: {respaldo}")
                
        except Exception as e:
            logger.error(f"Error al limpiar respaldos antiguos: {e}")
    
    def _intentar_cargar_respaldo(self) -> Optional[Dict]:
        """
        Intenta cargar el respaldo más reciente.
        
        Returns:
            Optional[Dict]: Datos del respaldo o None
        """
        try:
            respaldos = sorted(
                self.directorio_respaldos.glob("bodega_backup_*.json"),
                key=lambda p: p.stat().st_mtime,
                reverse=True
            )
            
            if not respaldos:
                logger.warning("No hay respaldos disponibles")
                return None
            
            # Intentar cargar el respaldo más reciente
            respaldo_reciente = respaldos[0]
            logger.info(f"Intentando cargar respaldo: {respaldo_reciente}")
            
            with open(respaldo_reciente, 'r', encoding='utf-8') as archivo:
                datos = json.load(archivo)
            
            if self._validar_estructura(datos):
                logger.info("Respaldo cargado exitosamente")
                return datos
            else:
                logger.error("Respaldo tiene estructura inválida")
                return None
                
        except Exception as e:
            logger.error(f"Error al cargar respaldo: {e}")
            return None
    
    def obtener_lista_respaldos(self) -> List[Dict]:
        """
        Obtiene lista de respaldos disponibles.
        
        Returns:
            List[Dict]: Lista de información de respaldos
        """
        try:
            respaldos = []
            for archivo in sorted(
                self.directorio_respaldos.glob("bodega_backup_*.json"),
                key=lambda p: p.stat().st_mtime,
                reverse=True
            ):
                respaldos.append({
                    "nombre": archivo.name,
                    "ruta": str(archivo),
                    "tamaño": archivo.stat().st_size,
                    "fecha": datetime.fromtimestamp(archivo.stat().st_mtime).isoformat()
                })
            return respaldos
        except Exception as e:
            logger.error(f"Error al obtener lista de respaldos: {e}")
            return []

