import time
import random
import sys

opciones = ["Spam", "Casa", "Parque", "Gym", "Dormir"]

vueltas = random.randint(20, 40)
delay = 0.05

for i in range(vueltas):
    opcion = opciones[i % len(opciones)]
    sys.stdout.write("\r🎡 Girando... " + opcion + "   ")
    sys.stdout.flush()
    time.sleep(delay)
    delay += 0.01  

resultado = random.choice(opciones)
sys.stdout.write("\r Resultado final: " + resultado + "   \n")
