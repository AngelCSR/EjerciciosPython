import os
os.system("clear")
lista=[6,14,11,3,2,1,15,19]

ind=int(input("Introduce el indice del valor que deses conocer: "))
def acceder_lista(list, indice):
    try:
        print(f"El valor del indice {indice} es: {list[indice]}")
    except IndexError:
        print(f"La lista no tiene el indice {indice}")

acceder_lista(lista,ind)