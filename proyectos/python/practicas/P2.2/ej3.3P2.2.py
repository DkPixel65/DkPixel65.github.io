# Ejercicio 3.3 practica 2.2
# Dado un entero x , utiliza una guarda en el patrón ( case 10 if x % 2 == 0: ) para verificar si es 10 y además es
# par, otro patrón para 10 no par y la opción por defecto.

x = int(input("Introduce un número: "))

match x:
    case 10 if x % 2 == 0:
        print("Es 10 y además es par")

    case 10:
        print("Es 10 pero no es par")

    case _:
        print("Es otro número")