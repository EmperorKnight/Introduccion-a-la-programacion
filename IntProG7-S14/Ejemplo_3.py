import os,pwinput

# def agregar_usuario(nombre, clave):
#     with open("Usuarios.txt","a") as archivo:
#         archivo.write(f"{nombre},{clave}\n")

# agregar_usuario("admin", "Admin123")
# agregar_usuario("Jose", "Clave123")    

# print("Usuarios agregados correctamente.")

def cargar_usuarios():
    usuarios = {}
    if os.path.exists("Usuarios.txt"):
        with open("Usuarios.txt", "r") as archivo:
            for linea in archivo:
                usuario, clave = linea.strip().split(",")
                usuarios[usuario] = clave 
    return usuarios

def inicio():
    print("Inicio de sesión")
    usuarios = cargar_usuarios()
    usuario = input("Ingrese su nombre de usuario: ")
    clave = pwinput.pwinput("Ingrese su contraseña: ",mask="*")
    
    if usuario in usuarios and usuarios[usuario] == clave:
        print("Acceso permitido")
        return True
    else:
        print("Usuario o contraseña incorrectos. Acceso denegado.\n")
        return False

if inicio():
    print("Bienvenido al sistema de gestión de estudiantes")