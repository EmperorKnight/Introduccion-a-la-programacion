# Simula el juego de “Piedra, papel o tijera” contra la computadora.

import random,os,pyfiglet

partidas = 0
ganadas = 0
empatadas = 0
perdidas = 0

def jugadores():
    os.system("cls || clear")

    titulo = pyfiglet.figlet_format("Bienvenido", font="fender")
    print(titulo)

    eleccion = ["tijera","piedra","papel"]
    bot = random.choice(eleccion)

    peticion = input("Escoja piedra, papel o tijera: ").strip().lower()
    if peticion not in eleccion:
        print("Debe introducir piedra, papel o tijera")
        regresar()
        return
    
    print("Eleccion del bot:",bot)
    
    jugar(peticion,bot)

def regresar():
    input("\nPresione enter para continuar con el juego...")
    jugadores()

def terminar():
    salir = input("\nSalir del juego? (s/n): ").lower()
    if salir == "s":
        os.system("cls || clear")
        print('====== Juego terminado ======')
        print("="*29)
        print(f"Rondas jugadas: {partidas:,}")
        print(f"Ganadas: {ganadas:,}, Porcentaje: {round((ganadas*100)/partidas)}%")
        print(f"Perdidas: {perdidas:,}, Porcentaje: {round((perdidas*100)/partidas)}%")
        print(f"Empatadas: {empatadas:,}, Porcentaje: {round((empatadas*100)/partidas)}%")
        print("="*29)
        exit()
    else:
        jugadores()

def jugar(peticion,bot):

    global partidas,ganadas,perdidas,empatadas
    partidas += 1

    if peticion == bot:
        print()
        empatadas += 1
        titulo = pyfiglet.figlet_format("Empate", font="4max")
        print(titulo)
    elif peticion == "piedra" and bot == "papel":
        print()
        perdidas += 1
        titulo = pyfiglet.figlet_format("Perdio", font="4max")
        print(titulo)
    elif peticion == "tijera" and bot == "piedra":
        print()
        perdidas += 1
        titulo = pyfiglet.figlet_format("Perdio", font="4max")
        print(titulo)
    elif peticion == "papel" and bot == "tijera":
        print()
        perdidas += 1
        titulo = pyfiglet.figlet_format("Perdio", font="4max")
        print(titulo)
    else:
        print()
        ganadas += 1
        titulo = pyfiglet.figlet_format("Victoria", font="4max")
        print(titulo)

    terminar()

jugadores()