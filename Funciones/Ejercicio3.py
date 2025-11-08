import os
os.system("clear")
lista=[6,14,11,3,2,1,15,19]

def validar_rango(num,minimo,maximo):
    if (num<=maximo) and (num>=minimo):
        return True
    else:
        return False
    # return minmo<=num<=maximo esto es equivalente al if /else de arriba
  

def pedir_numero():
    try:
        numero=int(input(" Introduce un numero: "))
    except ValueError:
        print("Introduce un numero ")

    if(validar_rango(numero,1,20)):
        if numero in lista:
            print(f"El numero {numero} esta en el rango [1,20], y En la lista ")
        else:
            print(f"El numero {numero} esta en el rango [1,20], pero no esta en la lista ")
    else:
        print(f"El numero {numero} no esta en el rango[1,20]")

pedir_numero()