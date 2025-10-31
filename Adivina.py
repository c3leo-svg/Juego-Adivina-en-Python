

import random


numero_secreto = random.randint(1,5)
adivina = False

print("Bienvenidos")

while not adivina:
    numero = int(input("Introduce un numero:  "))

    if numero == numero_secreto:
        print("FelicitacioneS")
        