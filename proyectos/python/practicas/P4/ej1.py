# 1. Escribe un programa que lea una cadena y devuelva un diccionario con la
# cantidad de apariciones de cada palabra en la cadena. Por ejemplo, si
# recibe “Qué lindo día que hace hoy” debe devolver: ‘que’: 2, ‘lindo’: 1,
# ‘día’: 1, ‘hace’: 1, ‘hoy’: 1

cadena = input("Introduce una frase: ")

palabras = cadena.lower().split()

apariciones = {}

for palabra in palabras:
    if palabra in apariciones:
        apariciones[palabra] = apariciones[palabra] + 1
    else:
        apariciones[palabra] = 1

print(apariciones)