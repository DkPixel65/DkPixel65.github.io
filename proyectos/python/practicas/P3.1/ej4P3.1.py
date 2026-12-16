# Ejercicio 4: Generación y Propiedades de range RANGOS
# Escribe el código Python equivalente utilizando la función range() convertida a lista para generar exactamente las
# siguientes secuencias:
# a) Números pares del 10 al 30 (ambos inclusive): [10, 12, 14, ..., 30]
# b) Secuencia descendente desde 50 hasta 5 de 5 en 5: [50, 45, 40, ..., 5]
# c) Dado el objeto r = range(3, 33, 3) , indica sin convertir a lista el valor de r.start , r.stop , r.step y el
# resultado de len(r) .

# a) Números pares del 10 al 30, ambos incluidos
a = list(range(10, 31, 2))
print("a)", a)

# b) Secuencia descendente desde 50 hasta 5, de 5 en 5
b = list(range(50, 4, -5))
print("b)", b)

# c) Propiedades del objeto range
r = range(3, 33, 3)

print("Inicio:", r.start)
print("Final:", r.stop)
print("Paso:", r.step)
print("Longitud:", len(r))