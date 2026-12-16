# Ejercicio 6 practica 1.2. Manipulación y formateo de cadenas
# Pide al usuario que introduzca su nombre completo en minúsculas (ejemplo: "juan carlos pérez" ).
# Muestra la cadena convertida a formato título mediante el método .title() .
# Muestra la longitud total del nombre utilizando len() .
# Divide el nombre en palabras individuales usando el método .split(' ') e imprime la lista resultante.

nombre = input("Introduce tu nombre completo en minúsculas: ")

print("Nombre en formato título:", nombre.title())
print("Longitud del nombre:", len(nombre))
print("Palabras:", nombre.split(" "))