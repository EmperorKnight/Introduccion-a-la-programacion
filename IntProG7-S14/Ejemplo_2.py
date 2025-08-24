import getpass, pwinput

Archivo = "estudiantes.txt"
Clave = "Admin123"

def inicio():
    print("Inicio de sesión")
    # intento = getpass.getpass("Ingrese la contraseña: ")
    intento = pwinput.pwinput("Ingrese la contraseña: ", mask="*")
    if intento == Clave:
        print("Acceso permitido")
        return True
    else:
        print("Contraseña incorrecta. Acceso denegado.\n")
        return False

if inicio():
    print("Bienvenido al sistema de gestión de estudiantes")


