# 5. Escribir dos funciones que permitan calcular:
# • La cantidad de segundos en un tiempo dado en horas, minutos y segundos.
# • La cantidad de horas, minutos y segundos de un tiempo dado en segundos.

def a_segundos(horas, minutos, segundos):
    total = horas * 3600 + minutos * 60 + segundos
    return total


def a_hms(segundos):
    horas = segundos // 3600
    segundos = segundos % 3600

    minutos = segundos // 60
    segundos = segundos % 60

    return horas, minutos, segundos


# Primera función
print("Conversión de horas, minutos y segundos a segundos")

horas = int(input("Introduce las horas: "))
minutos = int(input("Introduce los minutos: "))
segundos = int(input("Introduce los segundos: "))

total = a_segundos(horas, minutos, segundos)

print("Total de segundos:", total)


# Segunda función
print("\nConversión de segundos a horas, minutos y segundos")

segundos_totales = int(input("Introduce los segundos: "))

horas, minutos, segundos = a_hms(segundos_totales)

print("Horas:", horas)
print("Minutos:", minutos)
print("Segundos:", segundos)