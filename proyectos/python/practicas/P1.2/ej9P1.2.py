# Ejercicio 9 practica 1.2. Procesador y validador de datos
# Escribe un script en Python que simule la entrada de datos de una cesta de la compra:
# Pide al usuario que introduzca una lista de productos separados por comas (ejemplo: "pan, leche, huevos,
# manzanas" ).
# Limpia la cadena convirtiéndola toda a mayúsculas con .upper() y divídela en una lista de productos
# usando .split(',') .
# Verifica si el producto "LECHE" se encuentra en la lista utilizando el operador de pertenencia in .
# Usa las funciones predefinidas all() o any() para verificar que ninguno de los elementos de la lista sea una
# cadena vacía.
# Muestra un resumen formateado indicando la cantidad total de elementos y si la validación ha sido correcta.


productos = input("Introduce los productos separados por comas: ")

productos = productos.upper().split(",")

productos = [producto.strip() for producto in productos]

tiene_leche = "LECHE" in productos

validacion = all(producto != "" for producto in productos)

print("\n--- RESUMEN ---")
print("Cantidad de elementos:", len(productos))
print("¿Contiene LECHE?:", tiene_leche)
print("¿Validación correcta?:", validacion)