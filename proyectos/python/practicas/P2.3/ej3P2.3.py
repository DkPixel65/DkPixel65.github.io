# 3. Crea una función EscribirCentrado, que reciba como parámetro un texto y lo escriba centrado
# en pantalla (suponiendo una anchura de 80 columnas; pista: deberás escribir 40 - longitud/2
# espacios antes del texto). Además,subraya el mensaje utilizando el carácter = o cualquier otro
# si el usuario así lo quiere.

def EscribirCentrado(texto, caracter="="):
    espacios = int(40 - len(texto) / 2)

    print(" " * espacios + texto)
    print(" " * espacios + caracter * len(texto))


texto = input("Introduce un texto: ")
caracter = input("Introduce el carácter para subrayar: ")

if caracter == "":
    caracter = "="

EscribirCentrado(texto, caracter)