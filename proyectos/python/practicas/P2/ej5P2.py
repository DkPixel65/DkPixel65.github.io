# Ejercico 5 practica 2. Varía el ejercicio anterior para indicar el número de intentos que ha necesitado.
# Fija un número máximo de intentos y no permitas que pase de ahí.

import random

numero_secreto = random.randint(1, 100)
intentos = 5

while intentos > 0:
    numero = int(input("Adivina el número (1-100): "))

    if numero == numero_secreto:
        print("¡Has acertado!")
        break
    elif numero < numero_secreto:
        print("El número a adivinar es mayor.")
    else:
        print("El número a adivinar es menor.")

    intentos = intentos - 1
    print("Te quedan", intentos, "intentos.")

if intentos == 0 and numero != numero_secreto:
    print("Has perdido. El número era", numero_secreto)