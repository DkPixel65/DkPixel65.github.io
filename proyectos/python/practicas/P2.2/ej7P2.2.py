# Ejercicio 7 practica 2.2 — Recorrido Múltiple con la Función zip()
# Recorre dos secuencias simultáneamente dentro de una estructura for utilizando la función zip() :
# for x, y in zip(range(1, 5), ["ana", "juan", "pepe"]):
# print(x, y)
# Observa el resultado por pantalla y responde en un comentario del código: ¿Qué lista o secuencia marca el final
# de la ejecución del bucle?


for x, y in zip(range(1, 5), ["ana", "juan", "pepe"]):
    print(x, y)

# El bucle termina cuando se acaba la secuencia más corta.
# En este caso, termina la lista ["ana", "juan", "pepe"],
# porque tiene 3 elementos, mientras que range(1, 5) tiene 4.