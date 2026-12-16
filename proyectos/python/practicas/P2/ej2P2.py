# Ejercicio 2 practica 2. Escribe un programa que pida un número entero entre uno y doce e imprima el
# número de días que tiene el mes correspondiente. Debes validar que el mes
# introducido es correcto, en caso contrario lo indicas y lo pides de nuevo.


mes = int(input("Introduce un número de mes (1-12): "))

while mes < 1 or mes > 12:
    print("Mes incorrecto.")
    mes = int(input("Introduce un número de mes (1-12): "))

if mes == 2:
    print("El mes tiene 28 días.")
elif mes == 4 or mes == 6 or mes == 9 or mes == 11:
    print("El mes tiene 30 días.")
else:
    print("El mes tiene 31 días.")