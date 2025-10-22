import random
print ("--------------------------------------------------------")
print ("1- Adivina el numero")
print ("2- Papel o Tijera")
print ("3- Ahorcado")
print ("------------------------------------------------------")
juego = int(input("Indica el numero del juego correspondiente: "))
if juego == 1 :
    print('Este juego trata de adivinar un numero del 1 al 10, tienes tres opciones')
    numero = random.randint(1,10)
    intentos = 3

    for intento in range(intentos):
        numero_usuario = int(input(f"Indica el numero (intento {intento + 1} de {intentos}): "))
        if numero_usuario < 1 or numero_usuario > 10:
            print('El numero ha de estar entre el 1 y el 10')
        elif numero_usuario > numero:
            print('El numero es mas pequeño!')
        elif numero_usuario < numero:
            print('El numero es mas grande')
        else:
            print('Acertaste')
            break  # Termina el ciclo si acierta
    else:
        print(f'No acertaste, el número era {numero}')
  
if juego == 3:
    listapalabras = [
    "manzana", "banana", "cereza", "dátil", "elefante", "bosque", "guitarra",
    "miel", "isla", "jungla", "cometa", "limón", "montaña", "cuaderno",
    "océano", "piano", "reina", "río", "sol", "tigre", "paraguas",
    "violeta", "cascada", "xilófono", "yate", "cebra", "alpha", "bravo",
    "charlie", "delta", "eco", "zorro", "golf", "hotel", "india",
    "julieta", "kilo", "lima", "mango", "néctar", "naranja", "papaya",
    "cuarzo", "rosa", "zafiro", "tulipán", "uranio", "violín", "sauce",
    "xenón", "milenio", "cáliz"
    ]
    aciertofinal = False
    numIntentos = 6
    def getPalabra(lista):
        palabra = random.choice(lista)
        return palabra
    
    def transformaPalabra(palabra):
        estado = []
        for letra in palabra:
            estado.append('_')
        return estado
    
    def remplazarletra(palabrasecreta, estado, letra):
        for n in range(0,len(palabrasecreta)):
            if letra == palabrasecreta[n]:
                estado[n] = letra
        return estado

    def compruebaEstado(estado):
        if '_' not in estado:
            return True
        
    def compruebaletra(letra, palabrasecreta, estado, numIntentos) :
        if letra in palabrasecreta:
            print('Has elegido una letra correcta')
            estado = remplazarletra(palabrasecreta, estado, letra)
        else:
             print('La letra no esta en la pantalla')
             numIntentos -= 1
        return estado, numIntentos
        
    def compruebaIntentos(numIntentos):
        if numIntentos != 0:
            print(f'Te quedan {numIntentos} intentos')
        else:
            print('Game Over! No te quedan intentos')
        


    
    palabrasecreta = getPalabra(listapalabras)
    estado = transformaPalabra(palabrasecreta)



    while aciertofinal == False and numIntentos > 0:    
        print(" ".join(estado))
        letra = input('Introduzca una letra: ')
        estado, numIntentos = compruebaletra(letra, palabrasecreta,estado, numIntentos)

        if compruebaEstado(estado):
            print('Has adivinado la palabra')
            aciertofinal = True
        else:
            compruebaIntentos(numIntentos)
            
if juego == 2:
    def escullnivell(): 
        opcionvalida = False
        while opcionvalida != True: 
            nivell = input('Introdueix nivell: \n Baix (1vida) \n Mig (2vidas) \n Alt (3vides)')
            if nivell > 1 and nivell >= 3:
                opcionvalida = True
            else:
                print('Opcion Incorrecta')
   
    nivell = escullnivell
    opUser = int(input('Escull la teva elecció: \n 0-Piedra \n1-Papel \n2-Tisores \n'))
    opRival = random.randint(0,3)
    puntUser = 0
    puntRival = 0

    if opUser == 0:
        if opRival == 0:
            print('El rival ha tret, pedra. Resultat: Empatat')
        elif opRival == 1:
            print('El rival ha tret, paper. Resultat: guanya PC')
            puntRival += 1
        else:
            print('El rival ha tret, paper. Resultat: guanya PC')