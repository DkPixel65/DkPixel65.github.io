# Ejercicio 2 practica 1.2. Ticket de compra y formateo avanzado
# Crea un script que pida el nombre de un producto, la cantidad comprada (entero) y el precio unitario en euros (flotante).
# Calcula el total sin IVA y el total con un 21% de IVA aplicado.
# Imprime el ticket formateado utilizando el método str.format() o f-strings.
# Alinea el nombre del producto a la izquierda en un ancho de 15 caracteres ( {:15} ), la cantidad centrada en 5
# espacios ( {:^5} ) y el precio final alineado a la derecha en 8 espacios con exactamente 2 decimales ( {:8.2f} ).

producto = input("Introduce el nombre del producto: ")
cantidad = int(input("Introduce la cantidad: "))
precio = float(input("Introduce el precio unitario: "))

total_sin_iva = cantidad * precio
total_con_iva = total_sin_iva * 1.21

print("\nTicket de compra")
print(f"{'Producto':15} {'Cantidad':^5} {'Precio':>8}")
print(f"{producto:15} {cantidad:^5} {total_con_iva:8.2f} €")