# 3. Dada una lista de cadenas, pide una cadena por teclado e indica si está en la lista,
# indica cuantas veces aparece en la lista, lee otra cadena y sustituye la primera por la
# segunda en la lista, y por último borra la cadena de la lista


lista = ["hola", "adios", "hola", "casa", "hola"]

cadena = input("Introduce una cadena: ")

if cadena in lista:
    print("La cadena está en la lista.")
    print("Aparece", lista.count(cadena), "veces.")

    nueva_cadena = input("Introduce la cadena por la que quieres sustituirla: ")

    for i in range(len(lista)):
        if lista[i] == cadena:
            lista[i] = nueva_cadena

    print("Lista después de sustituir:", lista)

    while cadena in lista:
        lista.remove(cadena)

    print("Lista después de borrar:", lista)

else:
    print("La cadena no está en la lista.")