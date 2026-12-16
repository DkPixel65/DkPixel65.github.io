# 5. Escribir una función filtrar_palabras() que tome una lista de palabras y un entero n, y
# devuelva las palabras que tengan más de n caracteres.

def filtrar_palabras(palabras, n):
    resultado = []

    for palabra in palabras:
        if len(palabra) > n:
            resultado.append(palabra)

    return resultado


lista = ["casa", "ordenador", "sol", "programacion", "pan"]

n = int(input("Introduce el número de caracteres: "))

print(filtrar_palabras(lista, n))