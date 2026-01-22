##########################################################################################################
# Proyecto Juego Stranger Things. Introducción
# 31/12/2025
# Lander De Pablos
# V1.0
##########################################################################################################
#IMPORTS
import time, sys, subprocess, pygame

##########################################################################################################
# FUNCIONES
def escribir_lento(texto, delay=0.075, pausa_larga=0.4):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        if letra in ".!?":
            time.sleep(pausa_larga)
        else:
            time.sleep(delay)
    print()


def escribir_mas_lento(texto, delay=0.4, pausa_larga=0.4):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        if letra in ".!?":
            time.sleep(pausa_larga)
        else:
            time.sleep(delay)
    print()

##########################################################################################################
# MÚSICA
pygame.mixer.init()
pygame.mixer.music.load("/home/lander/Documents/IMMUNE/01 - ANOTHER HIM.mp3")
pygame.mixer.music.play(-1)

##########################################################################################################
# VARIABLES
nombres_prohibidos = ["michel", "dustin", "will", "lucas"]
personalidades = ["despreocupado", "amable", "cabrón", "simpatico"]

amigos = []
aviso_dado = False

##########################################################################################################
# CÓDIGO
escribir_lento("Hola. Se bienvenido a esta historia")
escribir_lento("Para empezar, tienes que crear unos amigos")


for i in range(1, 4):
    while True:
        escribir_lento("Ahora")
        escribir_lento(f"Elije un nombre para el amigo {i}:")
        nombre = input("> ").lower()

        if nombre in nombres_prohibidos:
            if not aviso_dado:
                escribir_lento("Seguro.")
                escribir_lento("Esta historia no es la suya.")
                escribir_lento("Es la tuya.")
                escribir_lento("Inténtalo otra vez.")
                aviso_dado = True
                continue
            else:
                escribir_lento("Conque quieres actuar con tus reglas no?")
                escribir_mas_lento("Tu")
                escribir_mas_lento("NO")
                escribir_mas_lento("ERES")
                escribir_mas_lento("NADIE")
                escribir_mas_lento("EN")
                escribir_mas_lento("ESTE")
                escribir_mas_lento("MUNDO")

                
                time.sleep(1)

                pygame.mixer.music.stop()
                subprocess.run(["python3", "main.py"])
                sys.exit()
        else:
            break

    if i == 1:
        escribir_lento(f"{nombre}? Qué nombre más... interesante.")

    escribir_lento("Ahora dale una personalidad:")
    escribir_lento(", ".join(personalidades))

    personalidad = input("> ").lower()
    amigos.append((nombre, personalidad))

escribir_lento("Perfeccto")
escribir_lento("Realmente    Perfecto")
escribir_lento("Todo esto.")
pygame.mixer.music.stop()
escribir_mas_lento("Queda descartado")
escribir_mas_lento("Nadie decide su vida en este mundo")
escribir_mas_lento("TUS")
escribir_mas_lento("AMIGOS")
escribir_mas_lento("SON....")
subprocess.run(["python3", "main.py.py"])








