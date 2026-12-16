# Ejercicio 9 practica 2.2 — Parámetros Keyword (Valores por Defecto)
# Define la función operar(n1, n2, operador='+', respuesta='El resultado es ') que reciba dos parámetros posicionales y
# dos parámetros keyword con valor por defecto.
# Prueba el paso de parámetros por referencia realizando las siguientes llamadas:
# Con dos parámetros posicionales: operar(5, 7)
# Con dos parámetros posicionales y uno keyword: operar(4, 6, respuesta="La suma es")
# Con dos parámetros posicionales y dos keyword intercambiados: operar(4, 6, respuesta="La resta es",
# operador="-")


def operar(n1, n2, operador='+', respuesta='El resultado es '):

    if operador == '+':
        resultado = n1 + n2
    elif operador == '-':
        resultado = n1 - n2

    print(respuesta, resultado)


# 1. Dos parámetros posicionales
operar(5, 7)

# 2. Dos parámetros posicionales y un keyword
operar(4, 6, respuesta="La suma es")

# 3. Dos parámetros posicionales y dos keyword intercambiados
operar(4, 6, respuesta="La resta es", operador="-")