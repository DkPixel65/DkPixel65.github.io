# 5. ¿Es un anagrama?
# Escribe una función que reciba dos palabras y retorne un bool según sean o no
# anagramas: Un Anagrama consiste en formar una palabra reordenando TODAS las
# letras de otra palabra inicial.
# • NO hace falta comprobar que ambas palabras existan.
# • Dos palabras exactamente iguales no son anagrama.
palabra1=input("Escribe una palabra: ")
palabra2=input("Escribe otra palabra: ")
print("")

def anagrama(palabra1,palabra2):
    if(sorted(palabra1) == sorted(palabra2)):
        return True
    return False

if anagrama(palabra1,palabra2):
    print("Son anagramas.")
else:
    print("No es anagrama")