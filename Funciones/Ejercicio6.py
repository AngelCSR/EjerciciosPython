import os
import random
os.system("clear")

numSecreto=random.randint(1, 10)
i=0
def comprobar_intento(num_secreto, intento):

    if intento == num_secreto:
        print(f"Felicidades el {intento} es el numero secreto(1-10)")
        
        global i 
        i=1
    elif intento>num_secreto:
        print("El número introducido es mayor que el numero secreto")
    else:
        print("El número introducido es menor que el numero secreto")


while (i==0):
    try:
        numero=int(input("Introduce un numero para adivinar el numero secreto: "))
        comprobar_intento(numSecreto,numero)
    except ValueError:
        print("Introduce un numero válido")
