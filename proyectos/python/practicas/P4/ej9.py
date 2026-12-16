# 9. Escribir una función que reciba una lista de tuplas, y que devuelva un dic-
# cionario en donde las claves sean los primeros elementos de las tuplas, y

# los valores una lista con los segundos.
# Por ejemplo:
# l = [ ('Nola', 'don Pepito'), ('Nola', 'don Jose'), ('Buenos', 'días') ]

# { 'Nola': ['don Pepito', 'don Jose'], 'Buenos': ['días'] }

def agrupar_tuplas(lista):
    diccionario = {}

    for tupla in lista:
        clave = tupla[0]
        valor = tupla[1]

        if clave in diccionario:
            diccionario[clave].append(valor)
        else:
            diccionario[clave] = [valor]

    return diccionario


l = [('Nola', 'don Pepito'), ('Nola', 'don Jose'), ('Buenos', 'días')]

resultado = agrupar_tuplas(l)

print(resultado)