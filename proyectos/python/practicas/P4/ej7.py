# 7. Escribir un programa que gestione las facturas pendientes de cobro de
# una empresa. Las facturas se almacenarán en un diccionario donde la
# clave de cada factura será el número de factura y el valor el coste de la
# factura. El programa debe preguntar al usuario si quiere añadir una
# nueva factura, pagar una existente o terminar. Si desea añadir una nueva
# factura se preguntará por el número de factura y su coste y se añadirá al
# diccionario. Si se desea pagar una factura se preguntará por el número de
# factura y se eliminará del diccionario. Después de cada operación el
# programa debe mostrar por pantalla la cantidad cobrada hasta el
# momento y la cantidad pendiente de cobro.


facturas = {}
cobrado = 0

opcion = ""

while opcion != "3":

    print("\n--- GESTIÓN DE FACTURAS ---")
    print("1. Añadir factura")
    print("2. Pagar factura")
    print("3. Terminar")

    opcion = input("Elige una opción: ")

    if opcion == "1":

        numero = input("Introduce el número de factura: ")
        coste = float(input("Introduce el coste de la factura: "))

        facturas[numero] = coste

    elif opcion == "2":

        numero = input("Introduce el número de factura que quieres pagar: ")

        if numero in facturas:
            cobrado = cobrado + facturas[numero]
            del facturas[numero]
            print("Factura pagada correctamente.")
        else:
            print("La factura no existe.")

    elif opcion == "3":

        print("Finalizando el programa...")

    else:
        print("Opción incorrecta.")

    pendiente = sum(facturas.values())

    print("\n--- ESTADO DE LAS FACTURAS ---")
    print("Cantidad cobrada:", cobrado)
    print("Cantidad pendiente de cobro:", pendiente)