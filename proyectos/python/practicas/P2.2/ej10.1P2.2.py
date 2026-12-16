# Ejercicio 10.1 practica 2.2 — Argumentos Arbitrarios ( *args y **kwargs )
# Escribe dos funciones para trabajar con argumentos indefinidos:
# Una función sumar(*args) que reciba un número indefinido de argumentos fijos mediante * , itere sobre ellos
# acumulando la suma y devuelva el resultado. Pruébala con sumar(2) y sumar(2, 3, 4) .

def sumar(*args):
    resultado = 0

    for numero in args:
        resultado = resultado + numero

    return resultado


print(sumar(2))
print(sumar(2, 3, 4))