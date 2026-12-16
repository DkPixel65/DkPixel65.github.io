# Dado el siguiente código fuente, analiza el comportamiento del slicing e indica la salida exacta de cada instrucción
print() #sin ejecutarlo en el intérprete:
datos = ["DAW", 10, 20.5, ["Python", "Java", "C++"], True, "Salesianas"]
# # Responde qué devuelve cada expresión:
p1 = datos[1:4]
p2 = datos[3][1]
p3 = datos[-2:]
p4 = datos[::2]
datos[3].append("SQL")
p5 = datos[3]
# Cuestión adicional: Explica la diferencia técnica entre invocar datos.append(["HTML", "CSS"]) y
datos.extend(["HTML", "CSS"]) #en cuanto a la estructura resultante.

p1 = [10, 20.5, ["Python", "Java", "C++"]]
p2 = "Java"
p3 = [True, "Salesianas"]
p4 = ["DAW", 20.5, True]
p5 = ["Python", "Java", "C++", "SQL"]