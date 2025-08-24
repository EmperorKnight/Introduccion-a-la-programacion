# Crea una lista de 10 números y muestra solo los pares.

lista = [1,14,15,21,22,34,56,7,67,90]
pares = []
impares = []

for i in lista:
    if i % 2 == 0:
        pares.append(i)
    else:
        impares.append(i)

print(pares)
print(impares)