# Ejercicio 2 practica 1. Calcular el área de un círculo dado su radio (PI*radio2). Utiliza el módulo
# math de python para la constante PI

import math


radio:float=float(input('Introduce el radio: '))
area:float=2*math.pi*radio
print("El area es" ,area)