# Verifica si una palabra es un palíndromo.

def palabra_palindromo(palabra):
    palabra_str = palabra
    if palabra_str == palabra_str[::-1]:
        return True
    else:
        return False

palabra = input("Escriba una palabra: ")

resultado = palabra_palindromo(palabra)

if resultado == True:
    print(f"La palabra '{palabra}' es palindroma")
else:
    print(f"La palabra '{palabra}' no es palindroma")