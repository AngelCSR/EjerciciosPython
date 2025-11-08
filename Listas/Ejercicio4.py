import os
os.system("clear")

diccionario = {
    "Mikel":3,
    "Amaia":12,
    "Unai":5,
    "jon":8,
    "Ainoha":7,
    "Maite":5}
lista=[]
resultado=[]

for i in diccionario.values():

    if i not in lista:
        lista.append(i)
    
print(lista)

