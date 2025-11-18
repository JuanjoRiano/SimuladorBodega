# GUIA DE INSTALACION

## Requisitos Previos

### Software Necesario
- **Python 3.8 o superior**
- **pip** (incluido con Python)
- **tkinter** (normalmente incluido con Python)

### Verificar Instalacion de Python

```bash
python --version
# o
python3 --version
```

Debe mostrar Python 3.8.x o superior.

### Verificar tkinter

```bash
python -m tkinter
```

Debe abrir una ventana de prueba.

## Instalacion

### Opcion 1: Desde ZIP

1. **Descomprimir el archivo**
   ```bash
   unzip simulador-bodega-entrega3.zip
   cd simulador-bodega-entrega3
   ```

2. **Ejecutar la aplicacion**
   ```bash
   python main.py
   ```

### Opcion 2: Desde TAR.GZ

1. **Descomprimir el archivo**
   ```bash
   tar -xzf simulador-bodega-entrega3.tar.gz
   cd simulador-bodega-entrega3
   ```

2. **Ejecutar la aplicacion**
   ```bash
   python main.py
   ```

## Estructura de Directorios

```
simulador-bodega-entrega3/
├── main.py                  # Punto de entrada
├── demo_consola.py          # Demo en consola
├── src/                     # Codigo fuente
│   ├── model/              # Modelos
│   ├── view/               # Vista
│   ├── controller/         # Controlador
│   └── dao/                # Acceso a datos
├── tests/                   # Pruebas unitarias
├── docs/                    # Documentacion
├── respaldos/              # Respaldos (se crea automaticamente)
└── README.md
```

## Verificacion de Instalacion

### Ejecutar Pruebas

```bash
python -m unittest discover tests -v
```

**Resultado esperado:** 53/53 pruebas OK

### Ejecutar Demo

```bash
python demo_consola.py
```

Debe mostrar una demostracion completa.

## Solución de Problemas

### Python no encontrado

**Windows:**
1. Descargar Python desde python.org
2. Durante instalacion, marcar "Add Python to PATH"
3. Reiniciar terminal

**macOS:**
```bash
brew install python3
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get update
sudo apt-get install python3 python3-tk
```

### tkinter no disponible

**Linux:**
```bash
sudo apt-get install python3-tk
```

**macOS:**
tkinter viene incluido, si falta:
```bash
brew install python-tk
```

### Error de permisos

```bash
chmod +x main.py
python main.py
```

## Configuracion Avanzada

### Cambiar Dimensiones de Bodega

Editar `main.py`:

```python
controller = BodegaController(ancho=100, altura=10)
```

### Cambiar Archivo de Datos

Editar `src/dao/bodega_dao.py`:

```python
def __init__(self, archivo: str = "mi_bodega.json"):
```

## Desinstalacion

Simplemente eliminar la carpeta del proyecto:

```bash
rm -rf simulador-bodega-entrega3
```

Los datos guardados estan en:
- `bodega_data.json`
- `respaldos/*.json`

---

**Version:** 3.0  
**Fecha:** Noviembre 2025
