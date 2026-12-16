# 4. Crea una función “ConvertirEspaciado”, que reciba como parámetro un texto y devuelve una
# cadena con un espacio adicional tras cada letra. Por ejemplo, “Hola, tú” devolverá H o l a , t ú
# El usuario podrá indicar o no el número de espacios entre cada letra


def ConvertirEspaciado(texto, espacios=1):
    resultado = ""

    for letra in texto:
        resultado = resultado + letra + (" " * espacios)

    return resultado


texto = input("Introduce un texto: ")
espacios = input("¿Cuántos espacios quieres entre cada letra? ")

if espacios == "":
    espacios = 1
else:
    espacios = int(espacios)

print(ConvertirEspaciado(texto, espacios))