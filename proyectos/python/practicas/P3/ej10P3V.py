# 10. Simula el juego del Mastermind:
# Disponemos de dos fichas de cada uno de los siguientes colores: rojo, amarillo, azul,
# verde, blanco, negro y fucsia
# Jugaremos contra la máquina:
# 0. Objetivo del juego: adivinar una combinación de colores generada por el
# ordenador. Por ejemplo: R V N V Z
# 1. El ordenador genera una combinación de 5 colores (utilizando las dos fichas de
# cada uno de los colores mencionados arriba
# 2. El jugador propone una combinación. Por ejemplo: VANBR
# 3. El ordenador mostrará debajo de la combinación escrita por el jugador, para
# cada color, indicando si se ha acertado en la posición o si sólo se ha acertado
# porque esté en la combinación. El ordenador mostrará la letra correspondiente
# al código acertado en color y posición en el color correspondiente y mostrará
# un O en color naranja si solo hemos acertado el color, pero no la posición. Una
# X si no hemos acertado ni color ni posición. Por ejemplo:
# V A N B R Z V N R F
# O X N X O O V N 0 X

# 4. El jugador dispone de 6 intentos para adivinar la combinación


import random

colores = ["R", "A", "Z", "V", "B", "N", "F"]

intentos = 6
combinacion = []

# Creamos las dos fichas de cada color
fichas = []

for color in colores:
    fichas.append(color)
    fichas.append(color)

# Generamos 5 colores
while len(combinacion) < 5:
    ficha = random.choice(fichas)
    combinacion.append(ficha)
    fichas.remove(ficha)


print("MASTER MIND")
print("R = Rojo")
print("A = Amarillo")
print("Z = Azul")
print("V = Verde")
print("B = Blanco")
print("N = Negro")
print("F = Fucsia")

print("\nTienes 6 intentos.")


while intentos > 0:

    jugador = input("\nIntroduce 5 colores: ").upper()

    if len(jugador) != 5:
        print("Debes introducir exactamente 5 colores.")
        continue

    jugador = list(jugador)

    resultado = ["X", "X", "X", "X", "X"]

    # Copiamos la combinación
    colores_restantes = combinacion.copy()

    # PRIMERA PARTE:
    # Comprobamos color y posición
    for i in range(5):

        if jugador[i] == combinacion[i]:
            resultado[i] = jugador[i]
            colores_restantes[i] = ""

    # SEGUNDA PARTE:
    # Comprobamos colores correctos pero posición incorrecta
    for i in range(5):

        if resultado[i] == "X":

            if jugador[i] in colores_restantes:
                resultado[i] = "O"
                posicion = colores_restantes.index(jugador[i])
                colores_restantes[posicion] = ""

    print("Combinación:", jugador)
    print("Resultado:   ", resultado)

    # Comprobamos si ha ganado
    if jugador == combinacion:
        print("¡Has acertado la combinación!")
        break

    intentos = intentos - 1

    print("Te quedan", intentos, "intentos.")


if intentos == 0 and jugador != combinacion:
    print("\nHas perdido.")
    print("La combinación era:", combinacion)