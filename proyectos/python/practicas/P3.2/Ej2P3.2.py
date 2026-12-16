# 2. El chismoso del grupo
# Dos grupos de amigos hicieron una lista de videojuegos que les gustan
# a. ¿Qué juego les gusta a todos?
# b. ¿Cuáles son todos los juegos únicos que les gustan entre los dos grupos?
# c. ¿Qué juegos le gustan al Grupo A que no le gusten al Grupo B
GrupoA =[]
GrupoB =[]
print("Grupo A")
a=str(input("Introduce un juego (Fin para terminar)"))

while a.lower() != 'fin':
    GrupoA.append(a)
    a=str(input("Introduce un juego (Fin para terminar)"))
    
    
print("Grupo B")
b=str(input("Introduce un juego (Fin para terminar)"))

while b.lower() != 'fin':
    GrupoB.append(b)
    b=str(input("Introduce un juego (Fin para terminar)"))
    
interseccion = set(GrupoA) & set(GrupoB)
print("Juegos que gustan a ambos grupos:")
print(interseccion)

union =set(GrupoA)|set(GrupoB)
print("Juegos que gustan:")
print(union)

diferencia = set(GrupoA) - set(GrupoB)
print("Juegos que solo le gustan al grupo A:")
print(diferencia)