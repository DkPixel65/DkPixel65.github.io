# Ejercicio 4 practica 2. Crea una aplicación que permita adivinar un número. En primer lugar, la
# aplicación genera un número aleatorio. A continuación, va pidiendo números y
# va respondiendo si el número a adivinar es mayor o menor que el introducido.
# El programa termina cuando se acierta el número.

import random

numero_secreto = random.randint(1, 100)

numero = int(input("Adivina el número (1-100): "))

while numero != numero_secreto:

    if numero < numero_secreto:
        print("El número a adivinar es mayor.")
    else:
        print("El número a adivinar es menor.")

    numero = int(input("Introduce otro número: "))

print("¡Has acertado!")