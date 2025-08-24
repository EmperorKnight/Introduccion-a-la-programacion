import re,unicodedata

def purificar(texto):
    texto = "".join(c for c in unicodedata.normalize("NFD",texto) if unicodedata.category(c) != "Mn")
    texto = re.sub(r'[^a-zA-Z\s]','',texto)
    return texto.lower()

contador = 0
palabra = "python"

with open("Archivo.txt","r",encoding="utf-8") as archivo:
    lineas = archivo.readlines()
    lineas = [linea.strip() for linea in lineas if linea.strip()]
    
for i in lineas:
    limpio = purificar(i)
    limpio_2 = limpio.split(" ")
    for j in limpio_2:
        if j == palabra:
            contador += 1
    
    
print(contador)