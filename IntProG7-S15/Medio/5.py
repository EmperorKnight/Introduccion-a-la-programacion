# Verifica si una cadena contiene todas las letras del alfabeto (pangrama).

import re,unicodedata

alfabeto = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","q","r","s","t","u","v","w","x","y","z"]

confirmacion = []

frase = "abcdefghijklmnopqrstuvwxyz".lower()

def limpiar(texto):
    texto = "".join(c for c in unicodedata.normalize("NFD",texto))
    texto = re.sub(r'[^a-zA-Z\s]','',texto)
    return texto.lower()

frase1 = limpiar(frase)

for i in frase1:
    if i in confirmacion:
        pass
    else:
        confirmacion.append(i)

if len(confirmacion) == len(alfabeto):
    print("La frase que introdujo es un pangrama")
else:
    print("No es un pangrama")
