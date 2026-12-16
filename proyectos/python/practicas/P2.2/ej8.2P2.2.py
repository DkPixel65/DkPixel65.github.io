# Ejercicio 8.2 practica 2.2 — Definición de Función y Ámbito de Variables
# Define la función operar(a, b) donde la variable suma sea declarada como global y la variable resta sea
# una variable local. Muestra el resultado de llamar a la función e intenta acceder a ambas variables fuera de ella
# para comprobar el error NameError .

suma = 0

def operar(a, b):
    global suma
    
    suma = a + b
    resta = a - b
    
    print("Suma:", suma)
    print("Resta:", resta)


operar(10, 5)

print("Suma fuera de la función:", suma)
#print("Resta fuera de la función:", resta)