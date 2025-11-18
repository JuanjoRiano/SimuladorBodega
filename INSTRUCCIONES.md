# INSTRUCCIONES DE USO

## Inicio Rápido

### 1. Verificar Instalación de Python
```bash
python --version
# Debe ser Python 3.8 o superior
```

### 2. Ejecutar Pruebas
```bash
# Todas las pruebas
python -m unittest discover tests -v

# Solo pruebas de Pila
python -m unittest tests.test_pila -v

# Solo pruebas de Bodega
python -m unittest tests.test_bodega -v
```

### 3. Ejecutar Demo en Consola
```bash
python demo_consola.py
```

### 4. Ejecutar Interfaz Gráfica
```bash
python main.py
```

## Uso de la Interfaz Gráfica

### Almacenar Contenedor
1. Ingrese un código de 4 dígitos en el campo "Código"
2. Haga clic en "Almacenar"
3. El contenedor aparecerá en la primera columna disponible

### Retirar Contenedor
1. Ingrese el código del contenedor a retirar
2. Haga clic en "Retirar"
3. El sistema lo buscará y retirará (moviendo los superiores si es necesario)

### Buscar Contenedor
1. Ingrese el código a buscar
2. Haga clic en "Buscar"
3. Se mostrará en qué columna se encuentra

### Limpiar Bodega
1. Haga clic en "Limpiar Bodega"
2. Confirme la acción
3. Toda la bodega se vaciará

## Interpretación de la Visualización

- **Celdas azules**: Contenedores almacenados (con su código)
- **Celdas grises**: Espacios vacíos disponibles
- **Panel de estadísticas**: Información en tiempo real

## Validaciones

- Los códigos deben tener exactamente 4 dígitos
- No se permiten códigos duplicados
- La bodega tiene capacidad limitada (56 x 8 = 448 contenedores)

## Solución de Problemas

### "No module named tkinter"
En Linux/Ubuntu:
```bash
sudo apt-get install python3-tk
```

### Problemas con imports
Asegúrese de ejecutar desde el directorio raíz del proyecto:
```bash
cd simulador-bodega
python main.py
```

