# Ejercicio 1 practica 2.2 — Evaluación Numérica Simple, Doble y Múltiple
# Escribe scripts en Python para realizar el control de flujo sobre una variable numero :
# Implementa una alternativa simple ( if ) que compruebe si numero < 0 e imprima "Número es negativo" .
# Implementa una alternativa doble ( if-else ) que compruebe si numero < 0 e imprima "Número es negativo" , o
# en caso contrario "Número es positivo" .
# Implementa una alternativa múltiple ( if-elif-else ) que compruebe si el número es mayor que 0, menor que 0 o
# igual a 0, imprimiendo el mensaje correspondiente en cada caso.


numero = int(input("Introduce un número: "))

# Alternativa simple
if numero < 0:
    print("Número es negativo")


# Alternativa doble
if numero < 0:
    print("Número es negativo")
else:
    print("Número es positivo")


# Alternativa múltiple
if numero > 0:
    print("Número es positivo")
elif numero < 0:
    print("Número es negativo")
else:
    print("Número es cero")