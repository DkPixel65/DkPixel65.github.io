# Dados los siguientes conjuntos que representan las competencias de dos perfiles informáticos:
# dev_backend = {"Python", "SQL", "Docker", "Git", "Linux"}
# dev_frontend = {"HTML", "CSS", "JavaScript", "Git", "React"}
# Expresa en código Python utilizando operadores relacionales ( | , & , - , ^ ):
# 1. Habilidades totales que cubre la empresa combinando ambos perfiles (Unión).
# 2. Habilidades comunes compartidas por ambos perfiles (Intersección).
# 3. Habilidades exclusivas del desarrollador backend que no tiene el frontend (Diferencia).
# 4. Habilidades que domina uno u otro pero NO ambos a la vez (Diferencia simétrica).

dev_backend = {"Python", "SQL", "Docker", "Git", "Linux"}
dev_frontend = {"HTML", "CSS", "JavaScript", "Git", "React"}

# 1. Unión: todas las habilidades de ambos perfiles
union = dev_backend | dev_frontend
print("1. Habilidades totales:", union)

# 2. Intersección: habilidades que comparten
interseccion = dev_backend & dev_frontend
print("2. Habilidades comunes:", interseccion)

# 3. Diferencia: habilidades exclusivas de backend
diferencia = dev_backend - dev_frontend
print("3. Habilidades exclusivas de backend:", diferencia)

# 4. Diferencia simétrica: habilidades que tiene uno u otro, pero no ambos
diferencia_simetrica = dev_backend ^ dev_frontend
print("4. Habilidades no compartidas:", diferencia_simetrica)