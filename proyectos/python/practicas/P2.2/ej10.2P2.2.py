# Ejercicio 10.2 practica 2.2 — Argumentos Arbitrarios ( *args y **kwargs )
# Una función funcion3(semilla=1, **kwargs) que tome argumentos keyword arbitrarios mediante ** , recorra los
# valores con kwargs.values() y reste cada uno a la variable resultado . Pruébala invocando funcion3() y
# funcion3(semilla=3, a=4, b=5) .

def funcion3(semilla=1, **kwargs):
    resultado = semilla

    for valor in kwargs.values():
        resultado = resultado - valor

    return resultado


print(funcion3())
print(funcion3(semilla=3, a=4, b=5))