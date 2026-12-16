# Ejercicio 8.3 practica 2.2 — Definición de Función y Ámbito de Variables
# Define una constante global PI = 3.1415 (en mayúsculas) y crea la función area(radio) que calcule y retorne
# PI * radio ** 2 .

PI = 3.1415

def area(radio):
    return PI * radio ** 2


print(area(5))