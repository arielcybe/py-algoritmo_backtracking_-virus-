📋 Descripción General

Este programa implementa un algoritmo de difusión viral en una matriz bidimensional (tablero) utilizando backtracking. Simula cómo un "virus" se propaga por regiones del mismo número y luego "infecta" regiones adyacentes con el número más común encontrado, con el objetivo de convertir todo el tablero en un solo número homogéneo.

🎯 Objetivo

Convertir todo el tablero en un único número mediante un proceso iterativo de "infección", comenzando desde la posición [0][0] del tablero.

📊 Características del Programa

-Tablero de tamaño mínimo 10×10 (validado)
-Números aleatorios entre 1 y 6 para llenar el tablero
-Visualización paso a paso del proceso de infección
-Uso de backtracking para encontrar regiones conectadas
-Estrategia greedy (elige siempre el número adyacente más común)

🧩 Estructura del Código

1.  Importaciones

    -from collections import Counter # Para contar frecuencias de números
    -from random import \* # Para generar números aleatorios

2.  Funciones Principales

    🔍 virus() - Backtracking para encontrar regiones

    def virus(tablero, fila, columna, numero, conjunto):
    """
    Encuentra todas las celdas conectadas con el mismo número
    usando backtracking (exploración en 4 direcciones)
    Parámetros: - tablero: matriz bidimensional - fila, columna: posición actual - numero: número que estamos buscando - conjunto: set donde guardamos las coordenadas encontradas
    """

    📊 poblacionAdyacenteMayor() - Buscar siguiente objetivo

    def poblacionAdyacenteMayor(tablero, conjunto):
    """
    Encuentra el número más común entre las celdas adyacentes al conjunto actual
    Retorna: - masComun: el número más frecuente entre los adyacentes - nuevoConjunto: set con todas las celdas de ese número adyacentes
    """

    💉 difusionMayor() - Infectar región

    def difusionMayor(tablero, conjuntoPrincipal, nuevoNumero):
    """
    Cambia todos los números del conjunto principal al nuevo número
    (simula la infección)
    """
    ✓ tableroHomogeneo() - Verificar estado final

    def tableroHomogeneo(tablero):
    """
    Verifica si todo el tablero tiene el mismo número
    Retorna: - True si todas las celdas son iguales - False en caso contrario
    """

🔄 Flujo del Programa

Fase 1: Configuración Inicial

Solicita dimensiones del tablero (mínimo 10×10)
Genera tablero con números aleatorios (1-6)
Muestra el tablero inicial
Identifica la primera región desde [0][0]

Fase 2: Proceso de Infección (Bucle Principal)

MIENTRAS el tablero NO sea homogéneo: 1. Encontrar número adyacente más común 2. Crear conjunto con todas las celdas de ese número 3. Combinar nuevo conjunto con el principal 4. "Infectar" todo el conjunto con el nuevo número 5. Mostrar tablero actualizado 6. Pausa para visualización 7. Si no hay adyacentes, terminar

📌 Conceptos Clave Utilizados

Backtracking
-Exploración recursiva en 4 direcciones (arriba, abajo, izquierda, derecha)
-Condiciones de borde para evitar salir del tablero
-Prevención de ciclos usando un set para coordenadas visitadas

Estructuras de Datos
-Matriz bidimensional: Representación del tablero
-Set: Almacenamiento de coordenadas sin duplicados
-Counter: Conteo de frecuencias de números adyacentes

Estrategia
-Greedy: Siempre elige el número más común entre los adyacentes
-No garantiza el mínimo número de pasos, pero es eficiente

🚀 Cómo Usar el Programa

1. Ejecutar el script Python
2. Ingresar número de columnas (≥10)
3. Ingresar número de filas (≥10)
4. Observar el tablero inicial generado aleatoriamente
5. Presionar Enter para ver cada paso de la infección
6. El programa termina cuando:
   -Todo el tablero es homogéneo, o
   -No hay más números adyacentes para infectar

⚠️ Limitaciones y Consideraciones

-El algoritmo puede no encontrar solución (termina sin homogeneizar)
-La estrategia greedy no garantiza el mínimo número de pasos
-El backtracking recursivo puede causar desbordamiento de pila en tableros extremadamente grandes
-El proceso es determinístico (siempre sigue el mismo patrón para un tablero dado)

🎨 Ejemplo Visual del Proceso text

Tablero Inicial: Después de paso 1: Después de paso 2:

-----[2, 1, 3]---------------[1, 1, 3]------------------[1, 1, 1]---------

-----[2, 2, 4]---------------[1, 1, 4]------------------[1, 1, 1]---------

-----[5, 2, 6]---------------[5, 1, 6]------------------[1, 1, 1]---------

📚 Posibles Mejoras

-Implementar búsqueda de camino óptimo (no greedy)
-Añadir límite de profundidad a la recursión
-Guardar estadísticas del proceso (número de pasos, tiempo, etc.)
-Permitir diferentes estrategias de selección de números

🐛 Depuración

El programa incluye pausas input("Continuar...") después de cada paso y muestra:
-Conjunto actual de coordenadas infectadas
-Tablero después de cada infección
-Mensajes de estado del proceso
