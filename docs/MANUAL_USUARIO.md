# MANUAL DE USUARIO - SIMULADOR DE BODEGA

## Introduccion

El Simulador de Bodega es una aplicacion para gestionar el almacenamiento y retiro de contenedores en el Puerto de Buenaventura. Este manual explica como usar todas las funcionalidades del sistema.

## Requisitos del Sistema

- Python 3.8 o superior
- Sistema operativo: Windows, macOS o Linux
- Memoria RAM: 512 MB minimo
- Espacio en disco: 50 MB

## Instalacion

### Paso 1: Verificar Python
```bash
python --version
```

Debe mostrar Python 3.8 o superior.

### Paso 2: Descomprimir el Proyecto
Extraer el archivo ZIP en la ubicacion deseada.

### Paso 3: Ejecutar la Aplicacion
```bash
cd simulador-bodega
python main.py
```

## Interfaz Principal

La interfaz esta dividida en tres areas principales:

### Panel de Control (Superior)
Contiene los controles para operar la bodega:

**Fila 1:**
- **Campo Codigo**: Ingrese codigos de 4 digitos numericos
- **Boton Almacenar**: Guarda un contenedor en la bodega
- **Boton Retirar**: Retira un contenedor por codigo
- **Boton Buscar**: Busca un contenedor en la bodega

**Fila 2:**
- **Checkbox Busqueda Recursiva**: Selecciona el metodo de busqueda
- **Boton Limpiar Bodega**: Vacia toda la bodega
- **Boton Validar Integridad**: Verifica el estado de la bodega
- **Boton Listar Todos**: Muestra todos los contenedores
- **Boton Guardar Estado**: Guarda el estado actual
- **Boton Cargar Estado**: Carga un estado guardado

### Panel Central (Visualizacion)
Muestra graficamente el estado de la bodega:
- **Celdas grises**: Espacios vacios
- **Celdas azules**: Contenedores almacenados
- Los colores mas oscuros indican mayor altura

### Panel Derecho
Dividido en dos secciones:

**Metricas Avanzadas:**
- Estadisticas de operaciones
- Analisis de movimientos
- Distribucion de ocupacion

**Historial de Operaciones:**
- Registro de todas las acciones realizadas
- Se actualiza en tiempo real

## Funcionalidades

### 1. Almacenar Contenedor

**Objetivo:** Guardar un nuevo contenedor en la bodega.

**Pasos:**
1. Ingresar un codigo de 4 digitos en el campo "Codigo"
2. Hacer clic en "Almacenar"
3. El sistema mostrara un mensaje de exito o error
4. El contenedor aparecera en la visualizacion

**Validaciones:**
- El codigo debe tener exactamente 4 digitos
- El codigo debe ser numerico
- No se permiten codigos duplicados

**Ejemplo:**
```
Codigo: 1234
Resultado: "Contenedor 1234 almacenado en columna 0"
```

### 2. Retirar Contenedor

**Objetivo:** Extraer un contenedor de la bodega.

**Pasos:**
1. Ingresar el codigo del contenedor a retirar
2. Hacer clic en "Retirar"
3. El sistema mostrara cuantos contenedores se movieron
4. La visualizacion se actualizara

**Comportamiento:**
- Si el contenedor esta en el tope: retiro directo
- Si hay contenedores encima: se desapilan temporalmente

**Ejemplo:**
```
Codigo: 1234
Resultado: "Contenedor 1234 retirado de columna 0 (se movieron 2 contenedores)"
```

### 3. Buscar Contenedor

**Objetivo:** Localizar un contenedor en la bodega.

**Pasos:**
1. Ingresar el codigo a buscar
2. (Opcional) Activar checkbox "Usar busqueda recursiva"
3. Hacer clic en "Buscar"
4. El sistema mostrara la ubicacion

**Metodos de Busqueda:**
- **Iterativo**: Busqueda secuencial estandar
- **Recursivo**: Busqueda usando recursion

**Ejemplo:**
```
Codigo: 5678
Resultado: "Contenedor 5678 encontrado en columna 3"
```

### 4. Validar Integridad

**Objetivo:** Verificar que la bodega esta en estado valido.

**Pasos:**
1. Hacer clic en "Validar Integridad"
2. El sistema verifica todas las columnas recursivamente
3. Muestra resultado de la validacion

**Verifica:**
- Ninguna columna excede su capacidad
- Todos los contenedores tienen codigos validos

### 5. Listar Todos los Contenedores

**Objetivo:** Ver todos los contenedores almacenados.

**Pasos:**
1. Hacer clic en "Listar Todos"
2. Se muestra dialogo con todos los codigos
3. Total de contenedores en bodega

**Implementacion:**
Usa recursion para recorrer todas las columnas.

### 6. Guardar Estado

**Objetivo:** Persistir el estado actual de la bodega.

**Pasos:**
1. Hacer clic en "Guardar Estado"
2. El sistema guarda en archivo JSON
3. Se crea un respaldo automatico
4. Confirmacion de guardado

**Archivo Generado:**
- `bodega_data.json`: Estado actual
- `respaldos/bodega_backup_[fecha].json`: Respaldos

**Formato del Archivo:**
```json
{
  "ancho": 56,
  "altura": 8,
  "columnas": [
    ["1234", "5678"],
    ["9012"],
    [],
    ...
  ],
  "metadata": {
    "fecha": "2025-11-13T10:30:00",
    "version": "3.0"
  }
}
```

### 7. Cargar Estado

**Objetivo:** Restaurar un estado guardado previamente.

**Pasos:**
1. Hacer clic en "Cargar Estado"
2. Confirmar que desea reemplazar estado actual
3. El sistema carga desde archivo
4. Visualizacion se actualiza

**Caracteristicas:**
- Valida estructura del archivo
- Maneja errores de archivo corrupto
- Intenta cargar desde respaldo si falla
- Preserva dimensiones originales

### 8. Limpiar Bodega

**Objetivo:** Vaciar completamente la bodega.

**Pasos:**
1. Hacer clic en "Limpiar Bodega"
2. Confirmar accion
3. Toda la bodega queda vacia

**ATENCION:** Esta accion no se puede deshacer a menos que haya guardado el estado previamente.

## Metricas Avanzadas

### Operaciones
- **Almacenamientos**: Total de contenedores agregados
- **Retiros**: Total de contenedores retirados
- **Busquedas**: Total de busquedas realizadas

### Movimientos
- **Total movidos**: Suma de todos los contenedores movidos
- **Promedio/retiro**: Promedio de contenedores movidos por retiro
- **Eficiencia**: Porcentaje de retiros sin movimientos
- **Sin movimiento**: Retiros del tope
- **Con movimiento**: Retiros con desapilamiento

### Distribucion
- **Altura maxima**: Altura maxima alcanzada
- **Ocupacion promedio**: Promedio de contenedores por columna
- **Desviacion**: Desviacion estandar de ocupacion
- **Mas ocupada**: Maxima cantidad en una columna
- **Menos ocupada**: Minima cantidad en una columna

## Manejo de Errores

### Errores Comunes

**"El codigo debe tener exactamente 4 digitos"**
- Solucion: Ingresar exactamente 4 digitos numericos

**"El contenedor [codigo] ya existe"**
- Solucion: Usar un codigo diferente

**"Contenedor [codigo] no existe en la bodega"**
- Solucion: Verificar el codigo ingresado

**"Bodega llena - No hay espacio disponible"**
- Solucion: Retirar contenedores para liberar espacio

**"Error al cargar estado"**
- Solucion: Verificar que existe archivo guardado
- El sistema intentara cargar desde respaldo automaticamente

### Recuperacion de Errores

El sistema incluye mecanismos de recuperacion:

1. **Respaldos Automaticos**
   - Se crean antes de cada guardado
   - Mantiene ultimos 5 respaldos
   - Ubicacion: carpeta `respaldos/`

2. **Validacion de Datos**
   - Verifica estructura de archivos
   - Valida codigos de contenedores
   - Detecta archivos corruptos

3. **Mensajes Descriptivos**
   - Todos los errores muestran mensajes claros
   - Historial registra errores

## Consejos de Uso

### Mejores Practicas

1. **Guardar Regularmente**
   - Guardar estado antes de operaciones masivas
   - Guardar antes de cerrar la aplicacion

2. **Validar Periodicamente**
   - Usar "Validar Integridad" regularmente
   - Especialmente despues de cargar estado

3. **Revisar Historial**
   - Monitorear operaciones en el panel derecho
   - Identificar patrones de uso

4. **Metricas de Eficiencia**
   - Buscar alto porcentaje de eficiencia
   - Minimizar movimientos en retiros

### Optimizacion

**Para minimizar movimientos:**
- Retirar contenedores del tope cuando sea posible
- Organizar secuencia de retiros

**Para mejor visualizacion:**
- Usar barra de desplazamiento para bodegas grandes
- Colores indican nivel de apilamiento

## Solución de Problemas

### La aplicacion no inicia
1. Verificar version de Python
2. Verificar que tkinter este instalado
3. Ejecutar desde directorio correcto

### No se puede guardar estado
1. Verificar permisos de escritura
2. Verificar espacio en disco
3. Revisar mensajes de error

### Visualizacion no se actualiza
1. Hacer clic en cualquier boton
2. Guardar y cargar estado
3. Reiniciar aplicacion

## Atajos de Teclado

- **Enter**: Ejecutar ultima accion (despues de ingresar codigo)
- **Esc**: Cerrar dialogos
- **Tab**: Navegar entre campos

## Contacto y Soporte

Para soporte tecnico o reportar problemas:
- Equipo: Juan Pablo Chavarro, Andres Moreno, Johan Galeano
- Universidad Sergio Arboleda
- Asignatura: Estructuras de Datos Lineales

---

**Version:** 3.0  
**Fecha:** Noviembre 2025  
**Entrega:** 3
