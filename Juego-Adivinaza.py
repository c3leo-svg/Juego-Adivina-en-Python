

import random


nuemro_secreto = random.randint(1,10)
adivinando = False

print("Bienvenido al juego")

while not adivinando:
    numero = int(input("Intruce un nuemro del 1 al 9 :  "))

    if numero == nuemro_secreto:
        print("Has adivinado")
        adivinando = True



    


    