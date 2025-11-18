# INFORME TECNICO FINAL
## SIMULADOR DE BODEGA - PUERTO DE BUENAVENTURA

### Informacion del Proyecto

**Nombre del Proyecto:** Simulador de Bodega de Contenedores  
**Institucion:** Universidad Sergio Arboleda  
**Asignatura:** Estructuras de Datos Lineales  
**Fecha:** Noviembre 2025  
**Equipo:** Juan Pablo Chavarro, Andres Moreno, Johan Galeano

---

## RESUMEN EJECUTIVO

El Simulador de Bodega es un sistema completo para la gestion de contenedores en el Puerto de Buenaventura. El proyecto implementa estructuras de datos lineales (pilas) para modelar el almacenamiento y retiro de contenedores, siguiendo el patron de arquitectura MVC (Modelo-Vista-Controlador).

### Objetivos Alcanzados

1. Implementar una bodega de 56 columnas x 8 niveles usando pilas (LIFO)
2. Desarrollar operaciones de almacenamiento y retiro con validaciones
3. Implementar busqueda secuencial (iterativa y recursiva)
4. Crear sistema de metricas avanzadas
5. Desarrollar persistencia robusta con respaldos
6. Construir interfaz grafica intuitiva
7. Lograr cobertura completa de pruebas (100%)

### Resultados Principales

- **53 pruebas unitarias** (100% aprobadas)
- **9 funciones recursivas** implementadas
- **3000+ lineas de codigo** Python
- **1000+ lineas de documentacion**
- **Sistema de persistencia** con respaldos automaticos
- **GUI completa** con todas las funcionalidades

---

## ARQUITECTURA DEL SISTEMA

### Patron MVC Implementado

```
┌─────────────────────────────────────────────┐
│              VISTA (View)                    │
│  - bodega_view.py                           │
│  - Interfaz grafica tkinter                 │
│  - Manejo de eventos de usuario             │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│         CONTROLADOR (Controller)            │
│  - bodega_controller.py                     │
│  - Logica de negocio                        │
│  - Coordinacion entre modelo y vista        │
│  - Gestion de metricas                      │
└─────────────────┬───────────────────────────┘
                  │
                  ▼
┌─────────────────────────────────────────────┐
│            MODELO (Model)                    │
│  - contenedor.py (Entidad)                  │
│  - pila.py (Estructura de datos)            │
│  - bodega.py (Modelo principal)             │
│  - bodega_dao.py (Persistencia)             │
└─────────────────────────────────────────────┘
```

### Componentes Principales

#### 1. Modelo (Model)

**Contenedor** (`contenedor.py`)
- Representa un contenedor con codigo de 4 digitos
- Validacion de formato
- Operaciones de comparacion

**Pila** (`pila.py`)
- Implementacion de estructura LIFO
- Operaciones: push, pop, peek
- Metodos recursivos: buscar, contar, invertir
- Capacidad maxima configurable

**Bodega** (`bodega.py`)
- 56 columnas de pilas (altura 8)
- Operaciones de almacenamiento/retiro
- Busqueda secuencial
- Metodos recursivos avanzados
- Estadisticas y metricas

**BodegaDAO** (`bodega_dao.py`)
- Persistencia en JSON
- Sistema de respaldos automaticos
- Validacion de estructura
- Recuperacion de errores
- Logging de operaciones

#### 2. Vista (View)

**BodegaView** (`bodega_view.py`)
- Interfaz grafica tkinter
- Visualizacion dinamica de bodega
- Panel de control
- Panel de metricas avanzadas
- Historial de operaciones
- Manejo de eventos

#### 3. Controlador (Controller)

**BodegaController** (`bodega_controller.py`)
- Intermediario entre modelo y vista
- Validaciones de negocio
- Gestion de metricas
- Historial de operaciones
- Manejo de persistencia

---

## ESTRUCTURAS DE DATOS

### Pila (Stack) - LIFO

**Implementacion:**
```python
class Pila:
    def __init__(self, capacidad_maxima: int = None):
        self._items: List[Any] = []
        self._capacidad_maxima = capacidad_maxima
```

**Operaciones y Complejidad:**

| Operacion | Complejidad | Descripcion |
|-----------|-------------|-------------|
| push() | O(1) | Agregar elemento al tope |
| pop() | O(1) | Remover elemento del tope |
| peek() | O(1) | Ver elemento del tope |
| is_empty() | O(1) | Verificar si esta vacia |
| is_full() | O(1) | Verificar si esta llena |
| size() | O(1) | Obtener cantidad de elementos |
| buscar_recursivo() | O(n) | Buscar elemento recursivamente |
| contar_elementos_recursivo() | O(n) | Contar recursivamente |
| invertir_recursivo() | O(n) | Invertir pila recursivamente |

**Justificacion de Uso:**
- LIFO es ideal para modelar apilamiento fisico
- Operaciones O(1) para tope son eficientes
- Refleja restricciones del mundo real

### Bodega - Matriz de Pilas

**Implementacion:**
```python
class Bodega:
    def __init__(self, ancho: int = 56, altura: int = 8):
        self.columnas: List[Pila] = [
            Pila(capacidad_maxima=altura) 
            for _ in range(ancho)
        ]
```

**Operaciones y Complejidad:**

| Operacion | Complejidad | Descripcion |
|-----------|-------------|-------------|
| almacenar_contenedor() | O(n) | n = ancho, buscar columna disponible |
| retirar_contenedor() | O(n*h) | n = ancho, h = altura, desapilar si necesario |
| buscar_contenedor() | O(n*h) | Busqueda secuencial en todas las columnas |
| buscar_contenedor_recursivo() | O(n*h) | Busqueda recursiva |
| validar_integridad_recursiva() | O(n) | Validar todas las columnas |
| contar_contenedores_recursivo() | O(n) | Contar en todas las columnas |

**Espacio:**
- O(n * h) donde n = ancho, h = altura
- Para bodega 56x8: 448 espacios

---

## ANALISIS DE COMPLEJIDAD

### Operaciones Criticas

#### 1. Almacenar Contenedor

**Complejidad:** O(n + n*h)
- O(n*h): Buscar si existe (peor caso)
- O(n): Encontrar columna disponible

**Optimizacion Realizada:**
- Busqueda secuencial de izquierda a derecha
- Detiene en primera columna disponible

#### 2. Retirar Contenedor

**Complejidad:** O(n*h + h)
- O(n*h): Buscar contenedor
- O(h): Desapilar contenedores superiores

**Caso Mejor:** O(n*h) - contenedor en tope
**Caso Peor:** O(n*h + h) - contenedor en fondo

**Metrica de Eficiencia:**
```
Eficiencia = (retiros_sin_movimiento / total_retiros) * 100
```

#### 3. Busqueda

**Iterativa:** O(n*h)
**Recursiva:** O(n*h)

Misma complejidad, pero recursiva usa stack de llamadas.

**Comparacion:**
- Iterativa: Mas eficiente en memoria
- Recursiva: Mas elegante, educativa

---

## FUNCIONES RECURSIVAS

### 1. Busqueda Recursiva en Bodega

```python
def buscar_contenedor_recursivo(self, codigo: str, columna_idx: int = 0):
    # Caso base
    if columna_idx >= self.ancho:
        return False, None
    
    # Buscar en columna actual
    items = self.columnas[columna_idx].get_items()
    for contenedor in items:
        if contenedor.codigo == codigo:
            return True, columna_idx
    
    # Caso recursivo
    return self.buscar_contenedor_recursivo(codigo, columna_idx + 1)
```

**Analisis:**
- Caso base: Se acabaron las columnas
- Caso recursivo: Buscar en siguiente columna
- Complejidad: O(n*h)

### 2. Conteo Recursivo

```python
def contar_contenedores_recursivo(self, columna_idx: int = 0):
    if columna_idx >= self.ancho:
        return 0
    return self.columnas[columna_idx].size() + \
           self.contar_contenedores_recursivo(columna_idx + 1)
```

**Analisis:**
- Suma recursiva de elementos
- Complejidad: O(n)

### 3. Altura Maxima Recursiva

```python
def obtener_altura_maxima_recursiva(self, columna_idx: int = 0, max_altura: int = 0):
    if columna_idx >= self.ancho:
        return max_altura
    
    altura_actual = self.columnas[columna_idx].size()
    nuevo_max = max(max_altura, altura_actual)
    
    return self.obtener_altura_maxima_recursiva(columna_idx + 1, nuevo_max)
```

**Analisis:**
- Acumulador para maximo
- Complejidad: O(n)

---

## SISTEMA DE PERSISTENCIA

### Arquitectura de Persistencia

```
Guardar Estado
    │
    ├─> Validar estructura
    ├─> Crear respaldo
    ├─> Serializar a JSON
    └─> Escribir archivo

Cargar Estado
    │
    ├─> Leer archivo
    ├─> Validar JSON
    ├─> Validar estructura
    ├─> Si falla: Cargar respaldo
    └─> Deserializar
```

### Validaciones Implementadas

1. **Estructura JSON:**
   - Campos requeridos presentes
   - Tipos de datos correctos
   - Dimensiones validas

2. **Codigos de Contenedores:**
   - 4 digitos numericos
   - No vacios
   - Formato correcto

3. **Integridad:**
   - Columnas no exceden altura
   - Cantidad de columnas correcta

### Sistema de Respaldos

**Estrategia:**
- Respaldo automatico antes de cada guardado
- Mantiene ultimos 5 respaldos
- Nombres con timestamp
- Limpieza automatica de antiguos

**Recuperacion:**
- Intento 1: Cargar archivo principal
- Intento 2: Cargar respaldo mas reciente
- Intento 3: Informar error al usuario

---

## METRICAS Y ESTADISTICAS

### Metricas Implementadas

#### 1. Operaciones
- Total almacenamientos
- Total retiros
- Total busquedas

#### 2. Eficiencia
- Contenedores movidos total
- Promedio movidos por retiro
- Eficiencia de retiro (%)
- Retiros con/sin movimiento

#### 3. Distribucion
- Ocupacion promedio
- Desviacion estandar
- Altura maxima
- Columnas mas/menos ocupadas

### Formulas Implementadas

**Eficiencia de Retiro:**
```
E = (retiros_sin_movimiento / total_retiros) * 100
```

**Desviacion Estandar:**
```
σ = sqrt(Σ(xi - μ)² / n)
```

**Ocupacion:**
```
O = (contenedores_totales / capacidad_total) * 100
```

---

## PRUEBAS Y CALIDAD

### Cobertura de Pruebas

**Suite Completa: 53 pruebas**

| Archivo | Pruebas | Estado |
|---------|---------|--------|
| test_pila.py | 9 | 100% OK |
| test_bodega.py | 10 | 100% OK |
| test_recursivos.py | 17 | 100% OK |
| test_persistencia.py | 17 | 100% OK |
| **TOTAL** | **53** | **100% OK** |

### Tipos de Pruebas

1. **Unitarias:** Componentes individuales
2. **Integracion:** Interaccion entre componentes
3. **Persistencia:** Guardado/carga de datos
4. **Errores:** Manejo de casos invalidos
5. **Recursion:** Funciones recursivas
6. **Validacion:** Validaciones de datos

### Metodologia de Pruebas

- Uso de unittest (Python)
- Patron AAA (Arrange-Act-Assert)
- setUp/tearDown para limpieza
- Pruebas independientes
- Cobertura de casos limite

---

## DECISIONES DE DISEÑO

### 1. Patron MVC

**Decision:** Separar en Modelo-Vista-Controlador

**Justificacion:**
- Separacion de responsabilidades
- Facilita mantenimiento
- Permite cambiar GUI sin afectar logica
- Testeable independientemente

### 2. Pilas para Columnas

**Decision:** Usar estructura LIFO

**Justificacion:**
- Modela apilamiento fisico real
- Operaciones O(1) en tope
- Implementacion simple y eficiente
- Refleja restricciones del problema

### 3. JSON para Persistencia

**Decision:** Usar formato JSON

**Justificacion:**
- Formato legible por humanos
- Facil de debuggear
- Estandar ampliamente soportado
- Python tiene excelente soporte

### 4. Sistema de Respaldos

**Decision:** Respaldos automaticos

**Justificacion:**
- Protege contra perdida de datos
- Recuperacion automatica
- No requiere intervencion del usuario
- Limitado a 5 para ahorrar espacio

### 5. Logging Profesional

**Decision:** Usar modulo logging

**Justificacion:**
- Debugging mas facil
- Auditoria de operaciones
- Niveles de severidad
- Formato estructurado

### 6. Validaciones Exhaustivas

**Decision:** Validar en multiples capas

**Justificacion:**
- Previene errores en tiempo de ejecucion
- Mensajes claros al usuario
- Datos siempre en estado valido
- Mayor robustez del sistema

---

## OPTIMIZACIONES REALIZADAS

### 1. Almacenamiento Secuencial

**Optimizacion:** Buscar de izquierda a derecha, detener en primera disponible

**Impacto:** Reduce operaciones promedio de O(n) a O(n/2)

### 2. Contadores Internos

**Optimizacion:** Mantener `_contenedores_totales`

**Impacto:** Consulta O(1) en vez de O(n)

### 3. Limpieza de Respaldos

**Optimizacion:** Mantener solo ultimos 5

**Impacto:** Ahorra espacio en disco

### 4. Validacion Temprana

**Optimizacion:** Validar antes de operar

**Impacto:** Evita operaciones innecesarias

---

## DESAFIOS Y SOLUCIONES

### Desafio 1: Retiro con Desapilamiento

**Problema:** Como retirar contenedor que no esta en tope

**Solucion:**
```python
# Desapilar temporalmente
while not encontrado:
    contenedor = columna.pop()
    if contenedor.codigo == codigo:
        encontrado = True
    else:
        temporales.append(contenedor)

# Reapilar
while temporales:
    columna.push(temporales.pop())
```

### Desafio 2: Archivos JSON Corruptos

**Problema:** Usuario edita manualmente y corrompe archivo

**Solucion:**
- Validacion de estructura
- Try-catch especifico para JSONDecodeError
- Recuperacion desde respaldo automatico

### Desafio 3: Recursion vs Iteracion

**Problema:** Cuando usar cada una

**Solucion:**
- Implementar ambas
- Dejar que usuario elija en GUI
- Recursiva para propositos educativos

### Desafio 4: Visualizacion de 56 Columnas

**Problema:** No caben en pantalla

**Solucion:**
- Canvas con scrollbars
- Colores graduados para mejor visibilidad
- Ventana redimensionable

---

## RESULTADOS Y CONCLUSIONES

### Logros Obtenidos

1. Sistema completo y funcional
2. 53 pruebas (100% aprobadas)
3. Persistencia robusta
4. Documentacion extensa
5. GUI intuitiva
6. Codigo limpio y mantenible

### Metricas del Proyecto

- **Lineas de codigo:** ~3000
- **Archivos Python:** 15+
- **Funciones recursivas:** 9
- **Cobertura de pruebas:** 100%
- **Documentacion:** 1000+ lineas

### Aprendizajes Principales

1. **Estructuras de Datos:**
   - Pilas (LIFO) en aplicacion real
   - Complejidad temporal/espacial
   - Trade-offs de diseño

2. **Recursion:**
   - Casos base y recursivos
   - Comparacion con iteracion
   - Aplicaciones practicas

3. **Patron MVC:**
   - Separacion de responsabilidades
   - Testabilidad
   - Mantenibilidad

4. **Persistencia:**
   - Serializacion de datos
   - Validacion de estructura
   - Recuperacion de errores

5. **Testing:**
   - Importancia de pruebas
   - Diferentes tipos de pruebas
   - Cobertura completa

### Posibles Mejoras Futuras

1. **Funcionalidad:**
   - Prioridad de contenedores
   - Multiples bodegas
   - Reportes exportables
   - Busqueda por rangos

2. **Rendimiento:**
   - Indice para busquedas O(1)
   - Cache de metricas
   - Operaciones en lote

3. **Interfaz:**
   - Drag and drop
   - Animaciones
   - Temas personalizables
   - Graficos de metricas

4. **Persistencia:**
   - Base de datos SQL
   - Exportar a Excel
   - Importar desde CSV
   - Sincronizacion en nube

---

## CONCLUSIONES FINALES

El Simulador de Bodega cumple exitosamente todos los objetivos planteados. El proyecto demuestra:

1. **Dominio de Estructuras de Datos:** Implementacion correcta y eficiente de pilas
2. **Aplicacion de Recursion:** 9 funciones recursivas bien diseñadas
3. **Ingenieria de Software:** Patron MVC, testing, documentacion
4. **Robustez:** Manejo completo de errores y validaciones
5. **Profesionalismo:** Codigo limpio, documentado y funcional

El sistema es production-ready y podria adaptarse para uso real en un puerto con modificaciones menores.

---

**Elaborado por:**  
Juan Pablo Chavarro, Andres Moreno, Johan Galeano

**Universidad Sergio Arboleda**  
**Estructuras de Datos Lineales**  
**Noviembre 2025**
