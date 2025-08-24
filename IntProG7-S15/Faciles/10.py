# Escribe un programa que pida al usuario una frase y cuente cuántas veces aparece cada una de las vocales (a, e, i, o, u). 
# Muestra el resultado para cada vocal por separado.

frase = input("Escriba una frase: ").lower()

a = 0
e = 0
i = 0
o = 0
u = 0

for j in frase:
    if j == "a":
        a += 1
    elif j == "e":
        e += 1
    elif j == "i":
        i += 1
    elif j == "o":
        o += 1
    elif j == "u":
        u += 1

print(a,e,i,o,u)