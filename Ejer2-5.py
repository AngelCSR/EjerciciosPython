#
# Python
import os
os.system("clear")
a="a"
b="FIN"
cont=0
suma=0
media=0.0
# El programa finaliza cuando el usuario introduce "FIN" y realiza un conteo de los numeros introducidos y la media de la suma de los numeros
while (a!=b):
    num=input("Introduce un numero o FIN para terminar\n")
    if (num!=b):
        cont = cont+1
        num = int(num)
        suma += num
        media = suma / cont
    if (num==b):
        a = b
print(f"Has introducidos {cont} numeros y la suma de los numeros es {suma} y la media es {media}")
    