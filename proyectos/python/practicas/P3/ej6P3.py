# 6. Haz un “motor de videojuegos” para dos personajes (pide los nombres por teclado):
# a) Empieza el combate y se decide aleatoriamente quien empieza
# b) Si ataca A restará su ataque a la defensa de B
# c) Cambio de turno. B realiza el ataque.
# d) Así hasta que un personaje sea derrotado.

import random

nombre1 = input("Introduce el nombre del primer personaje: ")
nombre2 = input("Introduce el nombre del segundo personaje: ")

personaje1 = [nombre1, random.randint(1, 10), random.randint(1, 15)]
personaje2 = [nombre2, random.randint(1, 10), random.randint(1, 15)]

personajes = [personaje1, personaje2]

print("\nPersonajes:")
print(personajes)

turno = random.randint(0, 1)

print("\nEmpieza", personajes[turno][0])

while personajes[0][2] > 0 and personajes[1][2] > 0:

    atacante = personajes[turno]
    defensor = personajes[1 - turno]

    print("\nAtaca", atacante[0])
    print("Ataque:", atacante[1])

    defensor[2] = defensor[2] - atacante[1]

    if defensor[2] < 0:
        defensor[2] = 0

    print("Defensa de", defensor[0], ":", defensor[2])

    if defensor[2] == 0:
        print("\n", defensor[0], "ha sido derrotado.")
        print("Gana", atacante[0])
    else:
        turno = 1 - turno