# Ejercicio 8 pratica 1.2. Conversión Unicode ( ord() y chr() )
# Escribe un programa que realice dos operaciones de conversión de caracteres:
# Pide una letra o símbolo al usuario y muestra su código punto de código Unicode utilizando ord() .
# Pide un número entero entre 65 y 90 (caracteres ASCII mayúsculas) y muestra el carácter correspondiente usando
# chr() .


caracter = input("Introduce una letra o símbolo: ")

print("Código Unicode:", ord(caracter))

numero = int(input("Introduce un número entre 65 y 90: "))

print("Carácter correspondiente:", chr(numero))