# 3. Continuar el programa: ahora nos pide un código morse donde cada letra
# está separada por espacios y nos da la cadena correspondiente. Utilizar el
# archivo con el código morse del ejercicio anterior
codigo = {
    'A': '.-', 'B': '-...', 'C': '-.-.',
    'D': '-..', 'E': '.', 'F': '..-.',
    'G': '--.', 'H': '....', 'I': '..',
    'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---',
    'P': '.--.', 'Q': '--.-', 'R': '.-.',
    'S': '...', 'T': '-', 'U': '..-',
    'V': '...-', 'W': '.--', 'X': '-..-',
    'Y': '-.--', 'Z': '--..', '1': '.----',
    '2': '..---', '3': '...--', '4': '....-',
    '5': '.....', '6': '-....', '7': '--...',
    '8': '---..', '9': '----.', '0': '-----',
    '.': '.-.-.-', ',': '--..--', ':': '---...',
    ';': '-.-.-.', '?': '..--..', '!': '-.-.--',
    '"': '.-..-.', "'": '.----.', '+': '.-.-.',
    '-': '-....-', '/': '-..-.', '=': '-...-',
    '_': '..--.-', '$': '...-..-', '@': '.--.-.',
    '&': '.-...', '(': '-.--.', ')': '-.--.-'
}

morse = input("Introduce el código morse: ")

letras = {valor: clave for clave, valor in codigo.items()}

for caracter in morse.split():
    if caracter in letras:
        print(letras[caracter], end="")
