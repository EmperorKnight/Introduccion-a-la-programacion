# Dado un número, encuentra todos los divisores primos.

import random

numero = random.randint(1,100)

primos = []

for i in range(2,numero+1):
    contador = 0
    for j in range(1,numero+1):
        primo = i % j
        if primo == 0:
            contador += 1

    if contador == 2:
        primos.append(str(i))
        
print(numero)
print(", ".join(c for c in primos))