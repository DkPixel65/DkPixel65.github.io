# 3. Escribir funciones que dadas dos cadenas de caracteres:
# • Indique si la segunda cadena es una subcadena de la primera. Por ejemplo,
# cadena es una subcadena de subcadena.
# • Devuelva la que sea anterior en orden alfabético. Por ejemplo, si recibe kde y
# gnome debe devolver gnome.


def es_subcadena(cadena1, cadena2):

    if cadena2 in cadena1:
        return True
    else:
        return False


def anterior_alfabeticamente(cadena1, cadena2):

    if cadena1 < cadena2:
        return cadena1
    else:
        return cadena2


cadena1 = input("Introduce la primera cadena: ")
cadena2 = input("Introduce la segunda cadena: ")

if es_subcadena(cadena1, cadena2):
    print("La segunda cadena es una subcadena de la primera.")
else:
    print("La segunda cadena no es una subcadena de la primera.")

print("La cadena anterior alfabéticamente es:", anterior_alfabeticamente(cadena1, cadena2))