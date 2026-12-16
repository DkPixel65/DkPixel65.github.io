# Ejercicio 1 practica 2. Supongamos que en un cajero automático queremos cargar una comisión
# mínima de 10€ por cualquier cantidad retirada inferior a 1000€ y 10€ más por
# cada unidad o fracción de 1000€ adicional (aclarando este galimatías bancario:
# cobramos 10€ por retiradas de 0 a 999€, 20€ por retiradas de 1000 a 1999€,
# 30€ por retiradas de 2000 a 2999€, y así sucesivamente).


cantidad = int(input("Introduce la cantidad retirada: "))

comision = (cantidad // 1000 + 1) * 10

print("La comisión es de", comision, "€")