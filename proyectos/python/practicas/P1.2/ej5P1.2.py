# Ejercicio 5 practica 1.2. Operadores de Identidad vs Igualdad ( == frente a is )
# Crea un programa que defina las variables a = 256 y b = 256 , y las listas x = [1, 2] y y = [1, 2] .
# Imprime el resultado de comparar a == b y a is b .
# Imprime el resultado de comparar x == y y x is y .
# Imprime los identificadores de memoria de cada objeto usando la función id() .
# Añade un comentario en tu código explicando por qué a is b devuelve True mientras que x is y devuelve
# False .


a = 256
b = 256

x = [1, 2]
y = [1, 2]

print("a == b:", a == b)
print("a is b:", a is b)

print("x == y:", x == y)
print("x is y:", x is y)

print("ID de a:", id(a))
print("ID de b:", id(b))
print("ID de x:", id(x))
print("ID de y:", id(y))

# a y b pueden apuntar al mismo objeto en memoria porque Python
# reutiliza algunos números enteros pequeños. Por eso a is b puede
# devolver True. En cambio, x e y son dos listas diferentes creadas
# por separado, aunque tengan el mismo contenido, por eso x is y
# devuelve False.