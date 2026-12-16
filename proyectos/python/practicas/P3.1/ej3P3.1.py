# Se dispone de un registro de un estudiante almacenado en una tupla:
# alumno = ("Rosa", "García", [8.5, 9.0, 10.0], 2026)
# Se pide:
# 1. Escribe la instrucción para desempaquetar la tupla en variables individuales: nombre , apellido , notas y
# anio .
# 2. ¿Es posible ejecutar alumno[0] = "Ana" ? Justifica tu respuesta.
# 3. ¿Es posible ejecutar alumno[2].append(7.5) ? Justifica técnicamente por qué se permite o se deniega esta
# operación dentro de una tupla inmutable.

alumno = ("Dani", "Calatayud", [8.5, 9.0, 10.0], 2026)

# 1. Desempaquetar la tupla
nombre, apellido, notas, anio = alumno

print("Nombre:", nombre)
print("Apellido:", apellido)
print("Notas:", notas)
print("Año:", anio)

# 2. Intentar modificar el nombre de la tupla
# alumno[0] = "Ana"
# Esta instrucción daría un error porque las tuplas son inmutables.

# 3. Añadir una nota a la lista que está dentro de la tupla
alumno[2].append(7.5)

print("Notas después de añadir una nota:", alumno[2])
print("Tupla completa:", alumno)