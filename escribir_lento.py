import sys
import time

def escribir_lento(texto, delay=0.05, pausa="-", pausa_larga=0.4):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        if letra == pausa:
            time.sleep(pausa_larga)
        else:
            time.sleep(delay)
    print()
x = input("Escribe algo: ")
escribir_lento(x, delay=0.05, pausa="-", pausa_larga=0.3)
