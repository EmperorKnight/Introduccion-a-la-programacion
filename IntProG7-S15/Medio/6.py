# Dada una cadena, invierte las palabras pero no las letras.

import random,re

cadena = "El avion no volo, pero si camino"

limpio = re.sub(r"[^a-zA-Z\s]",'',cadena)

lista = limpio.split(" ")

print(" ".join(random.sample(lista,k=len(lista))))