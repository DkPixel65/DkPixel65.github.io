# Ejercicio 3.1 practica 2.2
# Dado un entero x , utiliza un patrón múltiple ( case 10 | 20 | 30: ) para imprimir f"Matched: {x}" , y un caso
# comodín ( case _: ) para imprimir "No match found" .

x = int(input("Introduce un número: "))

match x:
    case 10 | 20 | 30:
        print(f"Matched: {x}")
    case _:
        print("No match found")