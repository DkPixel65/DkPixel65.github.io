# 4. Escribir un programa que implemente una agenda. En la agenda se po-
# drán guardar nombres y números de teléfono. El programa nos dará el

# siguiente menú:
# • Añadir/modificar: Nos pide un nombre. Si el nombre se encuentra en

# la agenda, debe mostrar el teléfono y, opcionalmente, permitir modi-
# ficarlo si no es correcto. Si el nombre no se encuentra, debe permitir

# ingresar el teléfono correspondiente.
# • Buscar: Nos pide una cadena de caracteres, y nos muestras todos los
# contactos cuyos nombres comiencen por dicha cadena.
# • Borrar: Nos pide un nombre y si existe nos preguntará si queremos
# borrarlo de la agenda.
# • Listar: Nos muestra todos los contactos de la agenda.
# Implementar el programa con un diccionario.



agenda = {}


def anadir_modificar():
    nombre = input("Introduce el nombre: ")

    if nombre in agenda:
        print("El teléfono actual es:", agenda[nombre])

        respuesta = input("¿Quieres modificarlo? (s/n): ")

        if respuesta.lower() == "s":
            telefono = input("Introduce el nuevo teléfono: ")
            agenda[nombre] = telefono
            print("Teléfono modificado correctamente.")

    else:
        telefono = input("Introduce el teléfono: ")
        agenda[nombre] = telefono
        print("Contacto añadido correctamente.")


def buscar():
    nombre = input("Introduce el comienzo del nombre que buscas: ")

    encontrado = False

    for contacto in agenda:
        if contacto.lower().startswith(nombre.lower()):
            print(contacto, ":", agenda[contacto])
            encontrado = True

    if encontrado == False:
        print("No se han encontrado contactos.")


def borrar():
    nombre = input("Introduce el nombre que quieres borrar: ")

    if nombre in agenda:
        print("Teléfono:", agenda[nombre])

        respuesta = input("¿Quieres borrar este contacto? (s/n): ")

        if respuesta.lower() == "s":
            del agenda[nombre]
            print("Contacto eliminado.")

    else:
        print("El contacto no existe.")


def listar():
    if len(agenda) == 0:
        print("La agenda está vacía.")
    else:
        print("\n--- CONTACTOS ---")

        for nombre in agenda:
            print(nombre, ":", agenda[nombre])


# Menú principal
opcion = ""

while opcion != "5":

    print("\n--- AGENDA ---")
    print("1. Añadir / modificar")
    print("2. Buscar")
    print("3. Borrar")
    print("4. Listar")
    print("5. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        anadir_modificar()

    elif opcion == "2":
        buscar()

    elif opcion == "3":
        borrar()

    elif opcion == "4":
        listar()

    elif opcion == "5":
        print("Saliendo de la agenda...")

    else:
        print("Opción incorrecta.")