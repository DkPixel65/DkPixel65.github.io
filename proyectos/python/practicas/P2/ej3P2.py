# Ejercicio 3 practica 2. Programa que lea un carácter por teclado y compruebe si es una letra
# mayúscula, minúscula o un dígito.

caracter= input("Introduce una letra: ")

if caracter.isupper():
    print(" Letra mayuscula")
elif caracter.islower():
    print(" Letra minuscula")
elif caracter.isdigit():
    print (" Numero")
else:
    print("No es una letra ni un dígito.")
