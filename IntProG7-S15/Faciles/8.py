# Pide 5 nombres al usuario y guárdalos en una lista.

lista = []

for i in range(1,6):
    nombre = input(f"Escriba el nombre de la persona #{i}: ")
    lista.append(nombre)

print(lista)