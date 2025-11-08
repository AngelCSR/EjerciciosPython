import os
os.system("clear")
lista = [12, 23, 5, 12, 92, 5, 12, 5, 29, 92, 64, 23]
frecuencia = {}

for num in lista:

     if num in frecuencia:
       frecuencia[num]+=1

     else:
         frecuencia[num]=1
       

print(frecuencia)
#{12: 3, 23: 2, 5: 3, 92: 2, 29: 1, 64: 1}