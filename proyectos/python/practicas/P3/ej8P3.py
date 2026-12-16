# 8. Definir una tupla con 10 edades de personas. Imprimir la cantidad de personas con
# edades superiores a 20. Puedes variar el ejercicio para que sea el usuario quien ingrese
# las edades.


edades = (15, 22, 18, 30, 25, 19, 40, 21, 16, 35)

cantidad = 0

for edad in edades:
    if edad > 20:
        cantidad = cantidad + 1

print("Personas mayores de 20:", cantidad)