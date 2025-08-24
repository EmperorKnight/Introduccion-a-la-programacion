Archivo = "estudiantes.txt"
Clave = "Admin123"

def inicio():
    print("Inicio de sesión")
    intento = input("Ingrese la contraseña: ")
    if intento == Clave:
        print("Acceso permitido")
        return True
    else:
        print("Contraseña incorrecta. Acceso denegado.\n")
        return False

if inicio():
    print("Bienvenido al sistema de gestión de estudiantes")
