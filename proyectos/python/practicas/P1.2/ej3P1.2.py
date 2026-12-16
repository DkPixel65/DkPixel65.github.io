# Ejercicio 3 practica 1.2. Representación de números y conversiones de base
# Pide un número entero al usuario mediante teclado. Muestra su representación en diferentes sistemas de numeración
# utilizando las funciones integradas de Python:
# Representación binaria con bin() .
# Representación octal con oct() .
# Representación hexadecimal con hex() .
# Desafío opcional: Convierte una cadena binaria introducida por el usuario (ej. "0b10101" ) de nuevo a un entero
# utilizando int(cadena, 2) .

numero = int(input("Introduce un número entero: "))

print("Binario:", bin(numero))
print("Octal:", oct(numero))
print("Hexadecimal:", hex(numero))