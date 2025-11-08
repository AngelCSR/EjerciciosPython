import os
os.system("clear")
lista1=[]
lista2=[]
for i in range (5):
    i=int(input(f"Introduce el {i+1} numero para la lista 1: "))
    lista1.append(i)
for a in range (5):
    a=int(input(f"Introduce el {a+1} numero para la lista 2: "))
    lista2.append(a)
i=0
nuevaLista=[]
for i in lista1:
    if (i in lista2) and (i not in nuevaLista):
        nuevaLista.append(i)

print(f"Lista 1 = {lista1}")
print(f"Lista 2 = {lista2}")
print(f"Resultado = {nuevaLista}")