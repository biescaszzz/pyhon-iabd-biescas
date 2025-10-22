
tablero = [
    [" ", " ", " "],
    [" ", " ", " "],
    [" ", " ", " "]
]


def mostrartablero():
    for i in range(len(tablero)):
        print(" | ".join(tablero[i]))
        if i < len(tablero) - 1:
            print("-" * 9)


def colocarficha(jugador):
    try: 
        fila = int(input(f"Jugador {jugador}, ingrese la fila (0, 1, 2): "))
        columna = int(input(f"Jugador {jugador}, ingrese la columna (0, 1, 2): "))
    except ValueError:
        print("Entrada inválida. Por favor, ingrese números enteros.")
        colocarficha(jugador)
        return

    if fila not in [0, 1, 2] or columna not in [0, 1, 2]:
        print("Posición fuera de rango. Intente con números entre 0 y 2.")
        colocarficha(jugador)
        return

    if tablero[fila][columna] == " ":
        tablero[fila][columna] = jugador
    else:
        print("La posición ya está ocupada. Intente de nuevo.")
        colocarficha(jugador)


def verificar_ganador():
    
    for fila in tablero:
        if fila.count(fila[0]) == 3 and fila[0] != " ":
            return True
    
    for col in range(3):
        if tablero[0][col] == tablero[1][col] == tablero[2][col] != " ":
            return True
    
    if tablero[0][0] == tablero[1][1] == tablero[2][2] != " ":
        return True
    if tablero[0][2] == tablero[1][1] == tablero[2][0] != " ":
        return True
    return False


def jugar():
    jugador_actual = "X"
    for turno in range(9):
        mostrartablero()
        colocarficha(jugador_actual)

        if verificar_ganador():
            mostrartablero()
            print(f"¡Felicidades! Ha ganado el jugador {jugador_actual}.")
            return

        jugador_actual = "O" if jugador_actual == "X" else "X"

    mostrartablero()
    print("¡Empate! No hay más movimientos posibles.")

jugar()
