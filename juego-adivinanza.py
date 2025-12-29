
import random
# Función Limpiar pantalla
import os
import time
import platform

from sympy import false


def limpiar():
    print("Esperando para limpiar pantalla")
    time.sleep(1)
    if platform.system()=="Windows":
        os.system('cls')
    else:
        os.system('clear')

#limpiar()


numero_secreto = random.randint(1, 100)
adivinado = False
cant_intentos = 0
cant_max_intentos = 5
adininado = false

print("¡Bienvenido al juego de adivinar el número secreto!")

while not adivinado:
    if not cant_intentos < cant_max_intentos:
        print("¡GAME OVER! No has podido adivinar dentro de los 5 intentos")
        break
    entrada = input("Introduce un número del 1 al 99: ") 
    numero = int(entrada)

    if numero == numero_secreto:
        print("¡Felicitaciones has adivinado el número secreto!")
        adivinado = True
    elif numero < numero_secreto:
        print("El número es mayor al ingresado")
    else:
        print("El número es menor al ingresado")
    cant_intentos += 1
    

