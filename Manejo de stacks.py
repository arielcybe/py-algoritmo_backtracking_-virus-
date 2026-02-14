#usar backtracking
#matriz empieza en izquierda superior [0][0]
#numeros de matriz entre 1 y 6

#-------------------------Inicio de codigo-------------------------
from collections import Counter
from random import *

#-------------------------Armar conjunto-------------------------
def virus(tablero, fila, columna, numero, conjunto):
    if (fila < 0 or fila >= len(tablero) or
        columna < 0 or columna >= len(tablero[0]) or
        tablero[fila][columna] != numero or
        (fila, columna) in conjunto):
        return
    conjunto.add((fila, columna))
    #Probar todas las direcciones: arriba, abajo, izquierda, derecha (Backtracking)
    virus(tablero, fila-1, columna, numero, conjunto)#Arriba
    virus(tablero, fila+1, columna, numero, conjunto)#Abajo
    virus(tablero, fila, columna-1, numero, conjunto)#Izquierda
    virus(tablero, fila, columna+1, numero, conjunto)#Derecha

#-------------------------Buscar valor para conjunto-------------------------
def poblacionAdyacenteMayor(tablero, conjunto):
    numerosAdyacentes = []
    direcciones = [(0, 1), (0, -1), (1, 0), (-1, 0)]#Derecha, Izquierda, Abajo, Arriba
    for (fila, columna) in conjunto:
        for i in direcciones:
            nuevaFila, nuevaColumna = fila+i[0], columna+i[1]
            if 0 <= nuevaFila < len(tablero) and 0 <= nuevaColumna < len(tablero[0]):
                numero = tablero[nuevaFila][nuevaColumna]
                if numero != tablero[fila][columna]:#Evitar incluir el número actual
                    numerosAdyacentes.append(numero)
    if numerosAdyacentes:
        total = Counter(numerosAdyacentes)
        masComun = total.most_common(1)[0][0]
        # Crear conjunto del número más común adyacente
        nuevoConjunto = set()
        for (fila, columna) in conjunto:
            for i in direcciones:
                nuevaFila, nuevaColumna = fila+i[0], columna+i[1]
                if (0 <= nuevaFila < len(tablero) and 
                    0 <= nuevaColumna < len(tablero[0]) and 
                    tablero[nuevaFila][nuevaColumna] == masComun):
                    virus(tablero, nuevaFila, nuevaColumna, masComun, nuevoConjunto)
        return masComun, nuevoConjunto
    return None, set()

#-------------------------Cambiar número de conjunto-------------------------
def difusionMayor(tablero, conjuntoPrincipal, nuevoNumero):
    for (fila, columna) in conjuntoPrincipal:
        tablero[fila][columna] = nuevoNumero

#-------------------------Verificar si el tablero es homogéneo-------------------------
def tableroHomogeneo(tablero):
    primerNumero = tablero[0][0]
    for fila in tablero:
        if any(celda != primerNumero for celda in fila):
            return False
    return True

#-------------------------Zona principal-------------------------
while True:
    x = int(input("Ingrese la cantidad de columnas (10 min): "))
    if x >= 10:
        break
    print("El tamaño minimo debe ser 10")
while True:
    y = int(input("Ingrese la cantidad de filas (10 min): "))
    if y >= 10:
        break
    print("El tamaño minimo debe ser 10") 
tableroInicial = [[randint(1,6) for i in range(y)] for j in range(x)]#Rellenado de tablero inicial con variables aleatorias
print("\nTablero inicial")
for i in tableroInicial:
    print(i)
print()
input("Continuar...")
posiciony = 0
posicionx = 0
inicio = tableroInicial[posiciony][posicionx]
conjuntoPrincipal = set()
# Crear el primer conjunto
virus(tableroInicial, posiciony, posicionx, inicio, conjuntoPrincipal)
while not tableroHomogeneo(tableroInicial):
    print("\nConjunto actual:")
    for (fila, col) in conjuntoPrincipal:
        print(f"({fila}, {col})", end=" ")
    print("\n")
    nuevoNumero, nuevoConjunto = poblacionAdyacenteMayor(tableroInicial, conjuntoPrincipal)
    if nuevoConjunto:
        conjuntoPrincipal.update(nuevoConjunto)#Combinar los conjuntos
        difusionMayor(tableroInicial, conjuntoPrincipal, nuevoNumero)
        print("\nTablero después de la infección:")
        for i in tableroInicial:
            print(i)
        print()
        input("Continuar...")
    else:
        break#Si no hay más conjuntos adyacentes
print("\nPrograma terminado")
input("\nContinuar...")


#-------------------------Zona de pruebas-------------------------
#-------------------------Seleccion de tamaño de tablero-------------------------
#x = int(input("Ingrese la cantidad de columnas: "))#Variable de prueba rapida
#while True:
#    x = int(input("Ingrese la cantidad de columnas (10 min): "))
#    if x >= 10:
#        break
#    print("El tamaño minimo debe ser 10")

#y = int(input("Ingrese la cantidad de filas: "))#Variable de prueba rapida
#while True:
#    y = int(input("Ingrese la cantidad de filas (10 min): "))
#    if y >= 10:
#        break
#    print("El tamaño minimo debe ser 10") 

#-------------------------Rellenado de tablero inicial y auxiliares-------------------------
#Rellenar matriz primerEnfermoa forma
#for i in range(y):
#    matriz.append([])
#    for j in range(x):
#        matriz[i].append(random.randrange(1,7))#numeros aletorios desde 1 hasta 6 en matriz

#Rellenar matrices segunda forma

#-------------------------Tablero inicial-------------------------
#Imprimir matriz primerEnfermoa forma
#print("\nTablero inicial")
#for i in range(y):
#    for j in range(x):
#        print(tableroInicial[i][j], end = ' ')
#    print()
#print()

#Imprimir matriz segunda forma
#print("\nTablero inicial")
#for i in tableroInicial:
#    print(i)
#print()

#print("\nTablero prueba")
#for i in tableroActualizacion:
#    print(i)
#print()
#print(type(i))

#print(main())