# Ejercicio 8.1 practica 2.2 — Definición de Función y Ámbito de Variables
# Define la función factorial(n) con su correspondiente docstring ( """Calcula el factorial de un número""" ) que
# calcule el producto acumulado con un bucle for i in range(1, n+1) y devuelva el resultado.




def factorial(n):
    """Calcula el factorial de un número"""
    
    resultado = 1

    for i in range(1, n + 1):
        resultado = resultado * i

    return resultado


print(factorial(5))