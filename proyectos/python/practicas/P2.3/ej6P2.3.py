# 6. Realiza una función que dependiendo de los parámetros que reciba: convierte a segundos o a
# horas:
# • Si recibe un argumento, supone que son segundos y convierte a horas, minutos y
# segundos.
# • Si recibe 3 argumentos, supone que son hora, minutos y segundos y los convierte a
# segundos.


def convertir(*args):

    if len(args) == 1:
        segundos = args[0]

        horas = segundos // 3600
        segundos = segundos % 3600

        minutos = segundos // 60
        segundos = segundos % 60

        return horas, minutos, segundos

    elif len(args) == 3:
        horas = args[0]
        minutos = args[1]
        segundos = args[2]

        total = horas * 3600 + minutos * 60 + segundos

        return total


print(convertir(3665))

print(convertir(2, 30, 15))