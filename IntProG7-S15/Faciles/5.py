# Cuenta cuántas veces aparece la letra "a" en una frase dada.

frase = "La vaca lola murio por absorber dioxido de carbono"

contador = 0

for i in frase.lower():
    if i == "a":
        contador += 1

print(contador)