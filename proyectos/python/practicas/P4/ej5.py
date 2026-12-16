# 5. Suponga un diccionario que contiene como clave el nombre de una
# persona y como valor una lista con todas sus “gustos”. Desarrolle un
# programa que agregue “gustos” a la persona:
# ◦ Si la persona no existe la agregue al diccionario con una lista que
# contiene un solo elemento.
# ◦ Si la persona existe y el gusto existe en su lista, no tiene ningún
# efecto.
# ◦ Si la persona existe y el gusto no existe en su lista, agrega el gusto a la
# lista.
# Se deja de pedir personas cuando introducimos el carácter “*”.
# La salida resultante debe escribirse



gustos = {}

persona = input("Introduce el nombre de una persona (* para terminar): ")

while persona != "*":

    gusto = input("Introduce un gusto: ")

    if persona not in gustos:
        gustos[persona] = [gusto]

    elif gusto not in gustos[persona]:
        gustos[persona].append(gusto)

    persona = input("\nIntroduce el nombre de una persona (* para terminar): ")


print("\n--- LISTA DE GUSTOS ---")

for persona in gustos:
    print(persona, ":", gustos[persona])
    