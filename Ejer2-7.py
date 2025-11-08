#
import os
import random
os.system("clear")

numSecreto=random.randint(1, 100)
acierto=False

for i in range(7):
    num=int(input("Introduce un número del 1 al 100\n"))
    if num == numSecreto:
        acierto=True
        break
    elif num>numSecreto:
        print("El número introducido es mayor que el numero secreto")
    else:
        print("El número introducido es menor que el numero secreto")
if not(acierto):
    print(f"El número que buscas es {num}. No has acertado en {i+1} intentos")
else:
    print(f"El número es {num}. Has acertado en {i+1} intentos")