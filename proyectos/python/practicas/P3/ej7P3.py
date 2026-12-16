# 7. Implementar un sistema de nombres donde queremos identificar el nombre más
# común. Pedimos al usuario que inserte los nombres ( -1 para terminar).
# Rosa, Luis, Juan, Rosa, Rosa, Pepe, Luis
# A continuación, se mostrará
# Rosa: 3
# Luis: 2
# Juan: 1
# Pepe:1


nombres = []

nombre = input("Introduce un nombre (-1 para terminar): ")

while nombre != "-1":
    nombres.append(nombre)
    nombre = input("Introduce un nombre (-1 para terminar): ")

for nombre in nombres:
    if nombre not in nombres[:nombres.index(nombre)]:
        print(nombre + ":", nombres.count(nombre))