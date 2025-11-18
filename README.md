# Simulador de Bodega - Puerto de Buenaventura

## Información General

**Asignatura:** Estructuras de Datos Lineales  
**Institución:** Universidad Sergio Arboleda - Escuela de Ciencias Exactas e Ingeniería  
**Programa:** Ciencias de la Computación e Inteligencia Artificial  
**Fecha:** Octubre - Noviembre 2025

**Equipo de Desarrollo:**
- Juan Pablo Chávarro
- Andrés Moreno
- Johan Galeano

## Objetivo General

Desarrollar un simulador gráfico para gestionar el almacenamiento y retiro de contenedores en una bodega del Puerto de Buenaventura utilizando pilas como estructura de datos principal.

## Objetivos Específicos

1. **Modelar la bodega** con pilas para representar cada columna de almacenamiento
2. **Permitir el retiro** de contenedores por código mediante búsqueda secuencial en pilas
3. **Visualizar el estado** de la bodega tras cada operación mediante una interfaz gráfica

## Descripción del Proyecto

El simulador gestiona una bodega con las siguientes características:

- **Capacidad:** 56 columnas × 8 niveles de altura = 448 contenedores
- **Identificación:** Cada contenedor tiene un código único de 4 dígitos
- **Estructura:** Cada columna es una pila (LIFO - Last In, First Out)
- **Almacenamiento:** Secuencial de izquierda a derecha y de abajo hacia arriba
- **Retiro:** Por código, con desapilamiento temporal si es necesario

## Arquitectura del Proyecto

El proyecto sigue el patrón **MVC (Modelo-Vista-Controlador)** y **DAO (Data Access Object)**:

```
simulador-bodega/
├── src/
│   ├── model/              # Modelos de datos
│   │   ├── contenedor.py   # Clase Contenedor
│   │   ├── pila.py         # Estructura de datos Pila
│   │   └── bodega.py       # Modelo principal de la bodega
│   ├── view/               # Interfaz gráfica
│   │   └── bodega_view.py  # Vista con tkinter
│   ├── controller/         # Lógica de negocio
│   │   └── bodega_controller.py
│   └── dao/                # Persistencia de datos
│       └── bodega_dao.py   # Acceso a datos (JSON)
├── tests/                  # Pruebas unitarias
│   ├── test_pila.py
│   └── test_bodega.py
├── docs/                   # Documentación
│   └── UML.md             # Diagramas UML en Mermaid
├── main.py                 # Punto de entrada
└── README.md
```

## Tecnologías Utilizadas

- **Lenguaje:** Python 3.8+
- **GUI:** tkinter (biblioteca estándar)
- **Persistencia:** JSON
- **Pruebas:** unittest

## Instalación y Ejecución

### Requisitos Previos

- Python 3.8 o superior
- tkinter (incluido en la mayoría de instalaciones de Python)

### Pasos para Ejecutar

1. **Clonar o descargar el proyecto:**
```bash
cd simulador-bodega
```

2. **Ejecutar el simulador:**
```bash
python main.py
```

### Ejecutar Pruebas Unitarias

```bash
# Probar la clase Pila
python -m unittest tests/test_pila.py

# Probar la clase Bodega
python -m unittest tests/test_bodega.py

# Ejecutar todas las pruebas
python -m unittest discover tests
```

## Funcionalidades

### 1. Almacenar Contenedor
- Ingrese un código de 4 dígitos
- Click en "Almacenar"
- El contenedor se añade secuencialmente a la primera columna con espacio

### 2. Retirar Contenedor
- Ingrese el código del contenedor a retirar
- Click en "Retirar"
- El sistema busca el contenedor y lo retira
- Si hay contenedores encima, se desapilan temporalmente

### 3. Buscar Contenedor
- Ingrese el código a buscar
- Click en "Buscar"
- El sistema indica si existe y en qué columna

### 4. Visualizar Estado
- La interfaz muestra gráficamente todas las columnas
- Los contenedores aparecen en azul con su código
- Las celdas vacías en gris

### 5. Estadísticas
- Contenedores totales / Capacidad
- Porcentaje de ocupación
- Columnas vacías, llenas y parciales
- Número de operaciones realizadas

## Estructuras de Datos

### Pila (Stack)
Implementación de pila con principio LIFO:
- `push(item)`: Agregar elemento al tope
- `pop()`: Remover y retornar elemento del tope
- `peek()`: Ver elemento del tope sin remover
- `is_empty()`: Verificar si está vacía
- `is_full()`: Verificar si está llena
- `size()`: Obtener cantidad de elementos

### Complejidad de Operaciones

| Operación | Complejidad |
|-----------|-------------|
| Almacenar | O(1) amortizado |
| Retirar (tope) | O(1) |
| Retirar (fondo) | O(h) donde h = altura |
| Buscar | O(w × h) donde w = ancho, h = altura |

## Algoritmos Implementados

### Búsqueda Secuencial
Para retirar un contenedor, se implementa búsqueda secuencial:
1. Buscar el contenedor en todas las columnas
2. Si se encuentra, desapilar elementos superiores temporalmente
3. Retirar el contenedor objetivo
4. Reapilar los elementos temporales

**Complejidad:** O(ANCHO × ALTURA) en el peor caso

## Diagramas UML

Los diagramas UML completos (en formato Mermaid) se encuentran en [`docs/UML.md`](docs/UML.md):

- Diagrama de Clases
- Diagrama de Secuencia (Almacenar y Retirar)
- Diagrama de Paquetes
- Diagrama de Casos de Uso
- Diagrama de Estados
- Diagrama de Arquitectura MVC

## Pruebas Unitarias

El proyecto incluye pruebas unitarias exhaustivas para:

### TestPila
- ✅ Pila vacía inicial
- ✅ Push y Pop de elementos
- ✅ Peek sin remover
- ✅ Comportamiento cuando está llena
- ✅ Operaciones en pila vacía
- ✅ Clear (limpiar)
- ✅ Orden LIFO

### TestBodega
- ✅ Bodega vacía inicial
- ✅ Almacenar contenedores
- ✅ No permitir duplicados
- ✅ Buscar contenedores
- ✅ Retirar contenedores (tope y fondo)
- ✅ Almacenamiento secuencial
- ✅ Bodega llena
- ✅ Limpiar bodega

## 👥 Contribuidores

- **Juan Pablo Chávarro** - Desarrollo
- **Andrés Moreno** - Desarrollo
- **Johan Galeano** - Desarrollo
---

**Universidad Sergio Arboleda**  
*Escuela de Ciencias Exactas e Ingeniería*  
*Programa de Ciencias de la Computación e Inteligencia Artificial*

---

## NOVEDADES ENTREGA 2

### Funciones Recursivas Implementadas

**Clase Bodega (5 metodos):**
- buscar_contenedor_recursivo() - Busqueda recursiva columna por columna
- contar_contenedores_recursivo() - Conteo recursivo total
- obtener_altura_maxima_recursiva() - Altura maxima mediante recursion
- validar_integridad_recursiva() - Validacion completa recursiva
- listar_codigos_recursivo() - Listado recursivo de todos los codigos

**Clase Pila (4 metodos):**
- buscar_recursivo() - Busqueda en pila
- contar_elementos_recursivo() - Conteo recursivo
- invertir_recursivo() - Inversion recursiva
- suma_elementos_recursiva() - Suma recursiva

### Sistema de Metricas Avanzadas
- Seguimiento de operaciones (almacenamientos, retiros, busquedas)
- Analisis de eficiencia de retiros
- Promedio de contenedores movidos
- Distribucion de ocupacion por columnas
- Desviacion estandar de ocupacion
- Altura maxima de apilamiento

### Interfaz Grafica Actualizada
- Panel de metricas avanzadas en tiempo real
- Historial de operaciones visible
- Checkbox para elegir busqueda recursiva/iterativa
- Boton de validacion de integridad
- Boton para listar todos los contenedores
- Diseño de 3 paneles organizados
- Colores graduados segun nivel
- Ventana mas grande (1400x800)

### Pruebas Unitarias Ampliadas
- 17 nuevas pruebas para funciones recursivas
- Total: 36/36 pruebas pasadas (100%)

---

Ver ENTREGA_2.md para documentacion completa de la Entrega 2.

---

## NOVEDADES ENTREGA 3

### Persistencia JSON Completa
- Guardar/cargar estado de bodega
- Validacion de estructura de datos
- Sistema de respaldos automaticos
- Recuperacion desde respaldo en caso de error
- Metadata en archivos (fecha, version)

### Manejo Robusto de Errores
- Validaciones exhaustivas en todas las operaciones
- Sistema de logging profesional
- Mensajes de error descriptivos
- Recuperacion automatica de errores
- Try-catch en puntos criticos

### Suite de Pruebas Completa
- 17 nuevas pruebas de persistencia y errores
- Total: 53/53 pruebas pasadas (100%)
- Cobertura completa del sistema
- Pruebas de integracion incluidas

### Documentacion Tecnica Extendida
- Manual de usuario completo (400+ lineas)
- Guia de instalacion detallada
- Ejemplos de uso
- Solucion de problemas
- Mejores practicas

### Sistema de Respaldos
- Creacion automatica antes de guardar
- Mantiene ultimos 5 respaldos
- Recuperacion automatica si falla carga
- Limpieza de respaldos antiguos

### Nuevos Botones en GUI
- Guardar Estado
- Cargar Estado

---

## DOCUMENTACION COMPLETA

Ver archivos en carpeta `docs/`:
- **MANUAL_USUARIO.md** - Manual completo de usuario
- **GUIA_INSTALACION.md** - Guia de instalacion
- **UML.md** - Diagramas UML

Ver archivos de entrega:
- **ENTREGA_1.md** - Documentacion Entrega 1
- **ENTREGA_2.md** - Documentacion Entrega 2
- **ENTREGA_3.md** - Documentacion Entrega 3

---

## RESUMEN FINAL DEL PROYECTO

### Estadisticas Generales
- **Archivos Python:** 15+
- **Lineas de codigo:** ~3000
- **Pruebas unitarias:** 53 (100% pasando)
- **Funciones recursivas:** 9
- **Documentacion:** 1000+ lineas

### Entregas Completadas

**Entrega 1 (30 octubre):**
- Estructura MVC completa
- Pilas (LIFO) implementadas
- Operaciones basicas funcionales
- GUI con tkinter
- 19 pruebas unitarias

**Entrega 2 (6 noviembre):**
- 9 funciones recursivas
- Sistema de metricas avanzadas
- Mejoras en GUI
- 17 pruebas nuevas (total 36)

**Entrega 3 (13 noviembre):**
- Persistencia JSON completa
- Manejo robusto de errores
- Sistema de respaldos
- Documentacion extensa
- 17 pruebas nuevas (total 53)

### Tecnologias Utilizadas
- Python 3.8+
- tkinter (GUI)
- unittest (pruebas)
- json (persistencia)
- logging (registro)
- pathlib (archivos)

---

**Version Final:** 3.0  
**Estado:** PROYECTO COMPLETO  
**Pruebas:** 53/53 OK (100%)

---

## ENTREGA 4 - PRESENTACION FINAL

### Documentacion de Presentacion

**Nuevos Documentos:**
- INFORME_TECNICO_FINAL.md (800+ lineas)
- GUIA_PRESENTACION.md (400+ lineas)
- demo_final.py (demo automatizado completo)

### Contenido del Informe Tecnico

- Resumen ejecutivo del proyecto
- Arquitectura del sistema completa
- Analisis de complejidad (temporal y espacial)
- Estructuras de datos detalladas
- Funciones recursivas explicadas
- Sistema de persistencia
- Decisiones de diseño justificadas
- Desafios y soluciones
- Optimizaciones realizadas
- Resultados y conclusiones

### Guia de Presentacion

- Estructura de presentacion (15-20 min)
- Script de demo paso a paso
- Puntos clave a destacar
- Manejo de preguntas frecuentes
- Consejos para presentar
- Checklist pre-presentacion

### Demo Automatizado

El archivo `demo_final.py` ejecuta una demostracion completa:
```bash
python demo_final.py
```

Muestra:
- Todas las funcionalidades del sistema
- Metricas y estadisticas
- Funciones recursivas en accion
- Persistencia con respaldos
- Manejo de errores
- Resumen del proyecto

---

## RESUMEN FINAL DEL PROYECTO COMPLETO

### Estadisticas Finales

**Codigo:**
- Lineas de codigo: ~3000
- Archivos Python: 15+
- Funciones recursivas: 9
- Clases: 6

**Pruebas:**
- Total: 53 pruebas
- Estado: 100% OK
- Cobertura: Completa

**Documentacion:**
- Total: 2750+ lineas
- Manuales: 3
- Guias tecnicas: 4
- Documentos de entrega: 4

### Cuatro Entregas Completadas

**Entrega 1 (30 oct):** Base del Sistema
- MVC, Pilas, GUI, 19 pruebas

**Entrega 2 (6 nov):** Funcionalidad Avanzada
- 9 recursivas, metricas, 36 pruebas

**Entrega 3 (13 nov):** Robustez y Documentacion
- Persistencia, respaldos, 53 pruebas

**Entrega 4 (20 nov):** Presentacion Final
- Informe tecnico, guia, demo

---

## ARCHIVOS DE PRESENTACION

**Documentacion Tecnica:**
- `docs/INFORME_TECNICO_FINAL.md`
- `docs/GUIA_PRESENTACION.md`
- `docs/MANUAL_USUARIO.md`
- `docs/GUIA_INSTALACION.md`

**Demos:**
- `demo_final.py` (presentacion)
- `demo_consola.py` (basico)
- `main.py` (GUI)

**Entregas:**
- `ENTREGA_1.md`
- `ENTREGA_2.md`
- `ENTREGA_3.md`
- `ENTREGA_4.md`

---

**Version Final:** 4.0  
**Estado:** PROYECTO FINALIZADO  
**Fecha:** 20 de Noviembre 2025  
**Pruebas:** 53/53 OK (100%)

**Universidad Sergio Arboleda**  
*Estructuras de Datos Lineales*
