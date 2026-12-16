# Ejercicio 4 practica 1.2. Repartidor de caramelos (División entera y módulo)
# Escribe un programa que solicite el número total de caramelos repartidos en un evento y el número de asistentes.
# Utiliza la función predefinida divmod(x, y) para obtener la división entera y el resto en una sola instrucción.
# Desempaqueta la tupla devuelta e imprime cuántos caramelos recibe cada participante y cuántos sobran en la caja.


caramelos = int(input("Introduce el número de caramelos: "))
asistentes = int(input("Introduce el número de asistentes: "))

por_persona, sobran = divmod(caramelos, asistentes)

print("Cada participante recibe", por_persona, "caramelos.")
print("Sobran", sobran, "caramelos en la caja.")