# 8. Genera un diccionario de Login(como el que se muestra en la figura)
# pidiendo los datos por teclado
# Una vez generado implementa un menú para añadir un usuario nuevo,
# eliminar un usuario, cambiar password de un usuario.


login = {}

# Crear el diccionario de usuarios
usuario = input("Introduce un usuario (* para terminar): ")

while usuario != "*":
    password = input("Introduce la contraseña: ")

    login[usuario] = password

    usuario = input("\nIntroduce otro usuario (* para terminar): ")


# Menú
opcion = ""

while opcion != "4":

    print("\n--- MENÚ LOGIN ---")
    print("1. Añadir usuario")
    print("2. Eliminar usuario")
    print("3. Cambiar contraseña")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":

        usuario = input("Introduce el nuevo usuario: ")

        if usuario not in login:
            password = input("Introduce la contraseña: ")
            login[usuario] = password
            print("Usuario añadido correctamente.")
        else:
            print("El usuario ya existe.")

    elif opcion == "2":

        usuario = input("Introduce el usuario que quieres eliminar: ")

        if usuario in login:
            del login[usuario]
            print("Usuario eliminado correctamente.")
        else:
            print("El usuario no existe.")

    elif opcion == "3":

        usuario = input("Introduce el usuario: ")

        if usuario in login:
            password = input("Introduce la nueva contraseña: ")
            login[usuario] = password
            print("Contraseña modificada correctamente.")
        else:
            print("El usuario no existe.")

    elif opcion == "4":

        print("Saliendo del programa...")

    else:
        print("Opción incorrecta.")

    print("\nDiccionario actual:")
    print(login)