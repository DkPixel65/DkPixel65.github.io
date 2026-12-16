# 2. Escriba un programa que pida la anchura de un triángulo y lo dibuje. El usuario decidirá si con
# el caracter por defecto * o cualquier otro. Utiliza dos funciones
# *
# * *
# * * *
# * *
# *

def dibujar_fila(cantidad, caracter):
    print((caracter + " ") * cantidad)


def dibujar_triangulo(anchura, caracter="*"):

    # Parte que aumenta
    for i in range(1, anchura + 1):
        dibujar_fila(i, caracter)

    # Parte que disminuye
    for i in range(anchura - 1, 0, -1):
        dibujar_fila(i, caracter)


anchura = int(input("Introduce la anchura del triángulo: "))

caracter = input("Introduce el carácter (pulsa Enter para usar *): ")

if caracter == "":
    caracter = "*"

dibujar_triangulo(anchura, caracter)