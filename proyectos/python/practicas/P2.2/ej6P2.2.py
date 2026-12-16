# Ejercicio 2.3 practica 2.2 — Sentencias break y continue
# Implementa dos scripts de prueba para analizar la interrupción del flujo en bucles:
# Escribe un bucle for con un bloque else . Introduce la instrucción break dentro del bucle bajo una condición
# dada. Comprueba y explica si el bloque else llega a ejecutarse o no tras romper la iteración.
# Escribe un bucle for que utilice la instrucción continue para saltar el resto de instrucciones de una iteración y
# pasar inmediatamente a la siguiente.


for i in range(1, 6):
    print("Número:", i)

    if i == 3:
        break
else:
    print("Hemos terminado")