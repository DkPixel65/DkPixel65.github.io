# 6. Escribir un programa que cree un diccionario de traducción español-
# inglés. El usuario introducirá las palabras en español y su traducción al

# inglés. Después pedirá una frase en español y utilizará el diccionario para
# traducirla palabra a palabra. Si una palabra no está en el diccionario debe
# dejarla sin traducir.


traducciones = {}

# Introducir palabras y traducciones
palabra = input("Introduce una palabra en español (* para terminar): ")

while palabra != "*":
    traduccion = input("Introduce su traducción al inglés: ")

    traducciones[palabra] = traduccion

    palabra = input("\nIntroduce otra palabra en español (* para terminar): ")

# Introducir la frase
frase = input("\nIntroduce una frase en español: ")

palabras = frase.split()
frase_traducida = ""

# Traducir palabra por palabra
for palabra in palabras:
    if palabra in traducciones:
        frase_traducida = frase_traducida + traducciones[palabra] + " "
    else:
        frase_traducida = frase_traducida + palabra + " "

print("\nFrase traducida:")
print(frase_traducida)