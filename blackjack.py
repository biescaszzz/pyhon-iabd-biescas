import random

mazo = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11] * 4


def pedir_carta(jugador, mazo):
    while True:
        print(f"\nTus cartas: {jugador}, total: {sum(jugador)}")
        decision = input("¿Quieres 'hit' para otra carta o 'stand' para plantarte? ").lower()

        if decision == "hit":
            carta = random.choice(mazo)
            print(f"Has recibido un {carta}")
            jugador.append(carta)
            
            while sum(jugador) > 21 and 11 in jugador:
                jugador[jugador.index(11)] = 1

            if sum(jugador) > 21:
                print("Te pasaste de 21! Tu total:", sum(jugador))
                break
        elif decision == "stand":
            break
        else:
            print("Opción inválida. Elige 'hit' o 'stand'.")
    
    return sum(jugador)

def turno_casa (casa, mazo):
    while sum(casa) < 17:
        carta = random.choice(mazo)
        print(f"La casa recibe un {carta}")
        casa.append(carta)
        
        while sum(casa) > 21 and 11 in casa:
            casa[casa.index(11)] = 1

    return sum(casa)

def blackjack():
    # Reparto inicial
    jugador = [random.choice(mazo), random.choice(mazo)]
    casa = [random.choice(mazo), random.choice(mazo)]

    print(f"Cartas iniciales del jugador: {jugador}, total: {sum(jugador)}")
    print(f"Primera carta visible de la casa: {casa[0]}")

    total_jugador = pedir_carta(jugador, mazo)

    if total_jugador > 21:
        print("¡Perdiste 😢!")
        return
    
    total_casa = turno_casa(casa, mazo)

    
    if total_casa > 21 or total_jugador > total_casa:
        print("¡Ganaste 😎!")
    elif total_jugador < total_casa:
        print("Perdiste 😢")
    else:
        print("Empate 😐")


blackjack()