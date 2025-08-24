# Crea una función que reciba una lista y devuelva la lista sin duplicados.

lista1 = ["1","1","2","2","3","3","4","4","5","5","6","6","7","7","8","8","9","9","10","10","11","11","<","<",">",">"]
print(lista1)

def sin_duplicado(lista):
    for i in lista:
        igual = i 
        if i == igual:
            lista.remove(i)
        else:
            continue

    print(lista)

sin_duplicado(lista1)