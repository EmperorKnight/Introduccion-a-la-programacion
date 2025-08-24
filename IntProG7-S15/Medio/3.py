# Dado un número, convierte su valor a binario sin usar bin().

import random

numero = random.randint(1,1000)
binarios = []
binario = ""
print(numero)

while True:
    normal = numero // 2
    residuo = numero % 2
    numero = normal

    binarios.append(str(residuo))
    binario += str(residuo)
    if numero == 0 or numero == 1:
        binarios.append(str(numero))
        binario += str(numero)
        break

print("".join(binarios[::-1]))
print(binario[::-1])