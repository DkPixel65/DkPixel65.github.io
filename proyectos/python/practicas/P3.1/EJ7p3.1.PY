# Ejercicio 7: Depuración e Inmutabilidad Integrada INTEGRACIÓN
# Un sistema recibe una lista de registros duplicados de accesos: [101, 102, 101, 105, 103, 102, 108] .
# Se requiere redactar un script que:
# 1. Elimine automáticamente los duplicados convirtiendo la lista a un conjunto.
# 2. Convierta el resultado en una tuple ordenada de menor a mayor.
# 3. Cree un frozenset de claves autorizadas {101, 102, 105, 110} e indique qué elementos del registro no
# están en la lista autorizada.

# 1. Lista de registros con duplicados
registros = [101, 102, 101, 105, 103, 102, 108]

# Convertimos la lista en un conjunto para eliminar duplicados
registros_unicos = set(registros)

print("Registros sin duplicados:", registros_unicos)

# 2. Convertimos el conjunto en una tupla ordenada
registros_ordenados = tuple(sorted(registros_unicos))

print("Tupla ordenada:", registros_ordenados)

# 3. Creamos un conjunto inmutable con las claves autorizadas
autorizados = frozenset({101, 102, 105, 110})

# Buscamos los registros que no están autorizados
no_autorizados = set(registros_ordenados) - autorizados

print("Registros no autorizados:", no_autorizados)