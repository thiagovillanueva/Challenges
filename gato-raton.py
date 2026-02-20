# PASO 1: Crear el laberinto y definir las posiciones del gato y el ratón
# El laberinto es una matriz de 5x5 sin paredes, donde 0 representa un espacio vacío.
laberinto = [

    [0, 0, 0, 0, 0],  # Fila 0
    [0, 0, 0, 0, 0],  # Fila 1
    [0, 0, 0, 0, 0],  # Fila 2
    [0, 0, 0, 0, 0],  # Fila 3
    [0, 0, 0, 0, 0]   # Fila 4
]

# El gato empieza arriba a la izquierda

gato = (0, 0)

# El ratón empieza en una posición con más espacio para maniobrar

raton = (2, 2)

# Definimos una salida para que el ratón pueda ganar escapando

salida = (4, 4)

# PASO 2:
# Creamos la función para los movimientos del gato y del ratón.
# Esta función recibe una posición actual y devuelve una lista
# con todas las posiciones posibles a las que se puede mover.

def obtener_movimiento_actual(posicion_actual):
    fila_actual, columna_actual = posicion_actual
    lista_de_movimientos = []
    direcciones = {
        "arriba": (-1, 0),
        "abajo": (1, 0),
        "izquierda": (0, -1),
        "derecha": (0, 1)
    }
   
    for cambio_fila, cambio_columna in direcciones.values():
       
        nueva_fila = fila_actual + cambio_fila
        nueva_columna = columna_actual + cambio_columna
      
        if 0 <= nueva_fila < 5 and 0 <= nueva_columna < 5:
            lista_de_movimientos.append((nueva_fila, nueva_columna))
    
    return lista_de_movimientos

# PASO 3:
# Función para calcular la distancia entre dos posiciones
# Usamos distancia Manhattan para saber si se acercan o se alejan

def distancia(pos1, pos2):
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

#  NUEVO PASO: EL CEREBRO DE LA IA algoritmo minimax basicamente
# Esta es la función Minimax. Aquí ocurre la RECURSIVIDAD (la función se llama a sí misma)
# y tiene los CASOS BASE para saber cuándo detenerse.

def algoritmo_minimax(pos_gato, pos_raton, profundidad, es_turno_raton):

    # CASO BASE 1: Si el ratón llegó a la salida (Puntaje muy alto/bueno para el ratón)
    
    if pos_raton == salida: return 100

    # CASO BASE 2: Si el gato atrapó al ratón (Puntaje muy bajo/malo para el ratón)
    
    if pos_gato == pos_raton: return -100

    # CASO BASE 3: Si llegamos al límite de profundidad
    #  (Frenamos la recursividad)

    if profundidad == 0: 

        return distancia(pos_gato, pos_raton) - distancia(pos_raton, salida)

    if es_turno_raton:

        # RECURSIVIDAD: El ratón busca maximizar su ventaja

        mejor_valor = -float('inf')

        for mov in obtener_movimiento_actual(pos_raton):
            valor = algoritmo_minimax(pos_gato, mov, profundidad - 1, False)
            mejor_valor = max(mejor_valor, valor)
        return mejor_valor
    else:
        # RECURSIVIDAD: El gato busca minimizar la ventaja del ratón

        mejor_valor = float('inf')
        for mov in obtener_movimiento_actual(pos_gato):
            valor = algoritmo_minimax(mov, pos_raton, profundidad - 1, True)
            mejor_valor = min(mejor_valor, valor)
        return mejor_valor

# PASO 4:
# Movimiento del gato
# El gato elige el movimiento que más reduzca la distancia al ratón
# De esta manera el gato intenta atrapar al ratón

def mover_gato(gato, raton):
    movimientos = obtener_movimiento_actual(gato)

    # Ahora usamos el Minimax para que el gato "piense" 3 jugadas adelante (Profundidad 3)
    # El gato elige el movimiento que MINIMICE el puntaje del ratón

    mejor_movimiento = min(movimientos, key=lambda m: algoritmo_minimax(m, raton, 3, True))
    return mejor_movimiento

# PASO 5:
# Movimiento del ratón
# El ratón elige el movimiento que busque la salida y se aleje del gato
# De esta manera el ratón intenta ganar llegando a la meta

def mover_raton(raton, gato, salida):
    movimientos = obtener_movimiento_actual(raton)

    # Aquí el ratón usa Minimax para MAXIMIZAR su puntaje analizando el futuro

    mejor_movimiento = max(movimientos, key=lambda m: algoritmo_minimax(gato, m, 3, False))
    return mejor_movimiento

# PASO 6:
# Función para mostrar el laberinto en pantalla
# G = gato, R = ratón, S = salida, . = espacio vacío

def mostrar_laberinto(gato, raton, salida):
    for i in range(5):
        fila = ""
        
        # Recorremos o dibujamos cada fila y columna de derecha a izquierda para mostar el laberinto con los simbolos correspondientes a cada cosa.
       
        for j in range(5):
            if (i, j) == gato:
                fila += " 😼 "
            elif (i, j) == raton:
                fila += " 🐭 "
            elif (i, j) == salida:
                fila += " # "
            else:
                fila += " . "
        print(fila)
    
    # Este print solamente es para separar los turnos y que sea mejor jajajajaj
    
    print()

# PASO 7:
# Bucle principal del juego
# El juego termina si el gato atrapa al ratón o el ratón llega a la salida

MAX_TURNOS = 15
turno = 0

# Añadimos la condición de que el ratón no haya llegado a la salida

while gato != raton and raton != salida and turno < MAX_TURNOS:
    print(f"Turno {turno}")
    mostrar_laberinto(gato, raton, salida)

    # El ratón mueve primero para intentar escapar

    raton = mover_raton(raton, gato, salida)
    
    # El gato solo mueve si el ratón no ha escapado todavía

    if raton != salida:
        gato = mover_gato(gato, raton)

    turno += 1

# Mostramos el estado final del laberinto
# Despues del bucle, Mostramos el estado final del laberinto para ver quién ganó o si el juego terminó por límite de turnos.

mostrar_laberinto(gato, raton, salida)

if raton == salida:
    print(" El ratón llegó a la salida y escapó. ¡Gana el ratón!")
elif gato == raton:
    print(" El gato atrapó al ratón. ¡Gana el gato!")
else:
    print(" El ratón se cansó y el gato terminó atrapándolo. ¡Gana el gato!")
