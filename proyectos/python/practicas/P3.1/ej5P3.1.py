# Ejercicio 5: Gestión de Elementos y Errores (add, remove, discard, pop) CONJUNTOS
# Analiza el siguiente fragmento de código sobre un conjunto de tecnologías:
# tech = {"Python", "SQL", "Git"}
# tech.add("Docker")
# tech.update(["Git", "AWS", "Linux"])
# # Operaciones de borrado:
# tech.discard("Java")
# # tech.remove("Java") <-- Cuestión A
# elem = tech.pop()
# Cuestión A: Explica la diferencia de comportamiento entre tech.discard("Java") y tech.remove("Java")
# cuando el elemento no existe en el conjunto.
# Cuestión B: ¿Qué valor elimina y retorna tech.pop() ? ¿Por qué no se puede garantizar cuál será?

tech = {"Python", "SQL", "Git"}

tech.add("Docker")
tech.update(["Git", "AWS", "Linux"])

# Operaciones de borrado
tech.discard("Java")

# Cuestión A: remove() provoca un error si el elemento no existe
# tech.remove("Java")

# Cuestión B: pop() elimina y devuelve un elemento cualquiera
elem = tech.pop()

print("Conjunto final:", tech)
print("Elemento eliminado:", elem)