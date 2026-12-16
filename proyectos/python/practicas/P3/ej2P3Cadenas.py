# 2. Crea un programa python que lea una cadena de caracteres y muestre la siguiente
# información:
# • La primera letra de cada palabra. Por ejemplo, si recibe Universal Serial Bus
# debe devolver USB.
# • Dicha cadena con la primera letra de cada palabra en mayúsculas. Por ejemplo,
# si recibe república argentina debe devolver República Argentina.
# • Las palabras que comiencen con la letra A. Por ejemplo, si recibe Antes de ayer
# debe devolver Antes ayer.

cadena = input("Introduce una cadena: ")

palabras = cadena.split()

# Primera letra de cada palabra
iniciales = ""

for palabra in palabras:
    iniciales = iniciales + palabra[0]

print("Primera letra de cada palabra:", iniciales)


# Primera letra de cada palabra en mayúscula
print("Primera letra en mayúscula:", cadena.title())


# Palabras que empiezan por A
palabras_a = ""

for palabra in palabras:
    if palabra[0].upper() == "A":
        palabras_a = palabras_a + palabra + " "

print("Palabras que empiezan por A:", palabras_a)