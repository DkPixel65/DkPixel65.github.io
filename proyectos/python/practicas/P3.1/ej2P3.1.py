# Ejercicio 2: Rastreo de Memoria (Referencia vs Valor) LISTAS
# Dado el siguiente fragmento, determina qué imprimirá cada instrucción final y justifica qué sucede en la memoria de
# Python:
# a = [1, 2, 3]
# b = a
# c = list(a)
# b.append(4)
# c.remove(2)
# print(f"a: {a}")
# print(f"b: {b}")
# print(f"c: {c}")
# Pregunta: ¿Qué método adicional permite realizar una copia por valor completa cuando tenemos listas anidadas
# (multidimensionales)?

a = [1, 2, 3]
b = a
c = list(a)

b.append(4)
c.remove(2)

print(f"a: {a}")
print(f"b: {b}")
print(f"c: {c}")


import copy

a = [[1, 2], [3, 4]]
b = copy.deepcopy(a)

b[0].append(5)

print("a:", a)
print("b:", b)