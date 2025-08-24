mayor = None
menor = None
lista = []

for i in range(3):
    numero = int(input("Introduzca los numero a comparar: "))
    lista.append(numero)

    if mayor is None or numero >= mayor:
        mayor = numero
    
    if menor is None or numero <= menor:
        menor = numero

print(lista)
print(mayor,menor)