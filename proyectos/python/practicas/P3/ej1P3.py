# 1. Lee por teclado números y guardalo en una lista, el proceso finaliza cuando
# metamos un número negativo. Muestra el máximo de los números guardado en la
# lista, muestra los números pares.

numeros = []

numero = int(input("Introduce un número: "))

while numero >= 0:
    numeros.append(numero)
    numero = int(input("Introduce un número: "))

print("Lista:", numeros)

print("Máximo:", max(numeros))

print("Números pares:")

for numero in numeros:
    if numero % 2 == 0:
        print(numero)