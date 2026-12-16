# 3. El traductor alienígena (Combinado: Listas + Tuplas + Conjuntos)
# Un mensaje espacial ha sido interceptado. Viene en una lista de palabras, pueden
# estar repetidas
# a. Qué palabras dijeron los alienígenas
# b. Convierte ese conjunto en una tupla ordenándola de alfabéticamente
# (puedes usar sorted() que devuelve una lista y luego transformarla a
# tupla).
# c. Cuenta cuántas veces se repite la palabra "zorg" en la lista original
# usando el método. count().

Aliens=[]

palabras = str(input("Introduce las palabras que mandaron los aliens(-1 para terminar)"))

while palabras!="-1":
    Aliens.append(palabras)
    palabras=str(input("Introduce las palabras que mandaron los aliens(-1 para terminar)"))

print(Aliens)
Aliens=Aliens.sort()
tupla=tuple(Aliens)
print(tupla)