"""
demo_consola.py
Demo en consola del simulador de bodega (sin GUI).
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from src.controller import BodegaController


def main():
    """
    Demostración en consola de las funcionalidades básicas.
    """
    print("=" * 60)
    print("SIMULADOR DE BODEGA - PUERTO DE BUENAVENTURA")
    print("Demo en Consola - Entrega 1")
    print("=" * 60)
    print()
    
    # Crear controlador con bodega pequeña para demostración
    controller = BodegaController(ancho=5, altura=3)
    
    print("✓ Bodega creada: 5 columnas x 3 niveles = 15 contenedores máximo")
    print()
    
    # Almacenar contenedores
    print("--- ALMACENANDO CONTENEDORES ---")
    contenedores = ["1234", "5678", "9012", "3456", "7890", "1111", "2222"]
    
    for codigo in contenedores:
        exito, mensaje, columna = controller.almacenar_contenedor(codigo)
        status = "✓" if exito else "✗"
        print(f"{status} {mensaje}")
    
    print()
    
    # Mostrar estadísticas
    print("--- ESTADÍSTICAS ---")
    stats = controller.obtener_estadisticas()
    print(f"Contenedores: {stats['contenedores_totales']}/{stats['capacidad_total']}")
    print(f"Ocupación: {stats['ocupacion_porcentaje']:.1f}%")
    print(f"Columnas vacías: {stats['columnas_vacias']}")
    print(f"Columnas llenas: {stats['columnas_llenas']}")
    print(f"Operaciones: {stats['operaciones_realizadas']}")
    print()
    
    # Buscar contenedor
    print("--- BUSCANDO CONTENEDORES ---")
    for codigo in ["1234", "9999"]:
        encontrado, columna = controller.buscar_contenedor(codigo)
        if encontrado:
            print(f"✓ Contenedor {codigo} encontrado en columna {columna}")
        else:
            print(f"✗ Contenedor {codigo} no existe")
    print()
    
    # Retirar contenedor del tope
    print("--- RETIRANDO CONTENEDOR DEL TOPE ---")
    exito, mensaje, columna, movidos = controller.retirar_contenedor("2222")
    print(f"✓ {mensaje}")
    print(f"  Contenedores movidos: {len(movidos)}")
    print()
    
    # Retirar contenedor del fondo
    print("--- RETIRANDO CONTENEDOR DEL FONDO ---")
    exito, mensaje, columna, movidos = controller.retirar_contenedor("1234")
    print(f"✓ {mensaje}")
    print(f"  Contenedores movidos: {len(movidos)}")
    if movidos:
        print(f"  Códigos movidos: {', '.join(c for c in movidos)}")
    print()
    
    # Estadísticas finales
    print("--- ESTADÍSTICAS FINALES ---")
    stats = controller.obtener_estadisticas()
    print(f"Contenedores: {stats['contenedores_totales']}/{stats['capacidad_total']}")
    print(f"Ocupación: {stats['ocupacion_porcentaje']:.1f}%")
    print(f"Operaciones realizadas: {stats['operaciones_realizadas']}")
    print()
    
    # Mostrar estado de la bodega
    print("--- ESTADO DE LA BODEGA ---")
    estado = controller.obtener_estado_bodega()
    for i, contenedores in enumerate(estado["columnas"]):
        if contenedores:
            print(f"Columna {i}: {' ← '.join(contenedores)}")
        else:
            print(f"Columna {i}: [vacía]")
    print()
    
    print("=" * 60)
    print("DEMO COMPLETADA")
    print("Para ejecutar la interfaz gráfica: python main.py")
    print("=" * 60)


if __name__ == "__main__":
    main()
