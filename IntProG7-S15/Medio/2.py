# Genera una contraseña aleatoria con letras, números y símbolos.

import random

elecciones = ["a","e","i","o","u","1","2","3","4","5","%","@"]
contraseña = ""

for i in range(8):
    contraseña += random.choice(elecciones)

print(contraseña)