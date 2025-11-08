import os
os.system("clear")

numeros=[12,23,5,29,92,64]
print(numeros)

ultimoNumero=numeros.pop()
numeros.insert(0,ultimoNumero)
print(numeros)

segundoElemento=numeros.pop(1)
numeros.append(segundoElemento)
print(numeros)

numeros.insert(0,14)
print(numeros)

resulFinal=0
for i in numeros:
    
    resulFinal+=i

numeros.append(resulFinal)
print(numeros)

lista2=[4,11,32]
numeros.extend(lista2)
print(numeros)

numeros.sort()
print(numeros)

numeros.clear()
print(numeros)