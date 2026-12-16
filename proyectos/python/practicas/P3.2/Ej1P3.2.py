# 1. El filtro del club de baile
# Organizas una fiesta para 25 personas, abres un formulario para que se apunte
# todo el que quiera, una persona puede apuntarse varias veces. Cuando cierras
# fecha:
# a. Elimina a los repetidos dejando solo una vez a cada persona
# b. Ordena la lista de invitados alfabéticamente.
# c. Si se ha superado el aforo, genera una letra aleatoriamente y crea una
# nueva lista con los nombres que empiecen con esa letra o posteriores. Si
# sigue habiendo más de 50 personas, genera otra letra posterior a la
# anterior y repite el proceso... Lo harás tantas veces como sea necesario.
# Genera una lista con todas las personas que se van quedando fuera de la
# fiesta. Si en el último descarte, no se llega a 25 personas, irás sacando de
# la lista de “espera” hasta completar el aforo.
# d. Imprime el mensaje: «Los elegidos de la fiesta son: [...]».

import random

# Lista de personas apuntadas
personas = []

nombre = input("Introduce un nombre (o escribe fin para terminar): ")

while nombre.lower() != "fin":
    personas.append(nombre)
    nombre = input("Introduce un nombre (o escribe fin para terminar): ")

# a) Eliminamos los nombres repetidos
personas = list(set(personas))

# b) Ordenamos alfabéticamente
personas.sort()

print("\nLista de invitados sin repetir:")
print(personas)

# Listas para organizar la fiesta
invitados = personas.copy()
espera = []

aforo = 25
letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
ultima_letra = -1

# c) Descartamos personas si se supera el aforo
while len(invitados) > aforo and ultima_letra < 25:

    # Elegimos una letra posterior a la anterior
    letra_posicion = random.randint(ultima_letra + 1, 25)
    letra = letras[letra_posicion]

    print("\nLetra elegida:", letra)

    # Separamos los invitados según su inicial
    nuevos_invitados = []

    for persona in invitados:
        if persona[0].upper() >= letra:
            nuevos_invitados.append(persona)
        else:
            espera.append(persona)

    invitados = nuevos_invitados
    ultima_letra = letra_posicion

    print("Personas que siguen dentro:", invitados)
    print("Personas en espera:", espera)

# Si quedan menos de 25 invitados, completamos con la lista de espera
espera.sort()

while len(invitados) < aforo and len(espera) > 0:
    invitados.append(espera.pop(0))

# Si excepcionalmente quedan más de 25, completamos el aforo
# con los primeros 25 nombres ordenados y el resto pasa a espera.
if len(invitados) > aforo:
    invitados.sort()
    espera = invitados[aforo:] + espera
    invitados = invitados[:aforo]

# d) Mostramos los elegidos
invitados.sort()

print("\nLos elegidos de la fiesta son:", invitados)
print("Total de invitados:", len(invitados))
print("Lista de espera:", espera)