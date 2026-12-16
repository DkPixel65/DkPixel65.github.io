# 9. Simula el juego de la lotería primitiva:
# a) Dibuja el boleto (sólo uno)
# b) Pide al usuario que introduzca sus números elegidos
# c) Realiza el sorteo
# d) Comprueba el boleto del usuario

import random

# a) Dibujamos el boleto
boleto = []

for i in range(6):
    print(i + 1, "-", end=" ")

print()


# b) Pedimos los números al usuario
for i in range(6):
    numero = int(input("Introduce tu número: "))
    boleto.append(numero)


# c) Realizamos el sorteo
sorteo = []

while len(sorteo) < 6:
    numero = random.randint(1, 49)

    if numero not in sorteo:
        sorteo.append(numero)


print("Números premiados:", sorteo)


# d) Comprobamos el boleto
aciertos = 0

for numero in boleto:
    if numero in sorteo:
        aciertos = aciertos + 1

print("Tu boleto:", boleto)
print("Has acertado", aciertos, "números.")