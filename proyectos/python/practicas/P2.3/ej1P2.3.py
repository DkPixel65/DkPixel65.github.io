# 1. Escribe una función que pinta un rectángulo en función de su altura y anchura. Opcionalmente
# se puede pasar el carácter con el que pintará
# * * * *
# * * * *

def rectangulo(altura, anchura, caracter="*"):
    for i in range(altura):
        print((caracter + " ") * anchura)


rectangulo(2, 4)