# 4. Escribir un programa python que dado una palabra diga si es un palíndromo. Un
# palíndromo Un palíndromo es una palabra, número o frase que se lee igual hacia
# adelante que hacia atrás. Ejemplo: reconocer. NO RECORRAS LA CADENA

palabra = input("introduce una palabra: ")

def es_Palindromo(palabra):
    palabraVuelta=palabra[::-1]
    if palabra == palabraVuelta:
        return True
    return False


if es_Palindromo(palabra):
    print("Es un palindromo")
else:
    print("No es un palidromo")