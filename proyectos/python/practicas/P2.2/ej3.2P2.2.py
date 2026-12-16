# Ejercicio 3.2 practica 2.2
# Dada una lista data , utiliza patrones de listas para identificar si contiene dos elementos ( case [x, y]: ) o tres
# elementos ( case [x, y, z]: ), imprimiendo los elementos capturados. Incluye el caso comodín para formatos
# desconocidos.


data = [1, 2]

match data:
    case [x, y]:
        print("La lista tiene dos elementos:")
        print("x =", x)
        print("y =", y)

    case [x, y, z]:
        print("La lista tiene tres elementos:")
        print("x =", x)
        print("y =", y)
        print("z =", z)

    case _:
        print("Formato desconocido")