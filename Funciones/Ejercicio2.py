import os
os.system("clear")

def sumar(a,b):
    
        sum=a+b
        print(f"La suma es {sum}")

try:
    var1=int(input("Introduce una variable: "))
    var2=int(input("Introduce otra variable: "))
except ValueError:
    print("¡Debes introducir un número!")
else:
    sumar(var1,var2)