# Ejercicio 11 practica 2.2 — Devolver Múltiples Resultados en Tuplas
# Crea una función operar(n1, n2) que retorne mediante la instrucción return tres datos guardados en una tupla:
# (n1+n2, n1-n2, n1*n2) .
# En el cuerpo principal del script, llama a la función con los valores 5, 2 y realiza la asignación múltiple sobre tres
# variables: suma, resta, producto = operar(5, 2) . Imprime los resultados obtenidos.

def operar(n1, n2):
    return (n1 + n2, n1 - n2, n1 * n2)


suma, resta, producto = operar(5, 2)

print("Suma:", suma)
print("Resta:", resta)
print("Producto:", producto)