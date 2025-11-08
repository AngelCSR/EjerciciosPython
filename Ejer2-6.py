#
# Python
import os
os.system("clear")
num=""
resul=0
salida="Salir"
while num != salida:
    num=int(input("\n Introduce: \n 1-Sumar dos numeros.\n 2-Restar dos numeros. \n 3-Multiplicar dos numeros. \n 4-Divir dos numeros\n 5-Salir\n"))
    num1 = int(input("\nIntroduce el primer numero\n"))
    num2 = int(input("\nIntroduce el segundo numero\n"))
    

    if num == 1:
       
        resul = num1+num2
        print(f"El resultado de la suma de {num1} y {num2} es: {resul}")
        continue
    elif num == 2:
        
        resul = num1-num2
        print(f"El resultado de la resta de {num1} y {num2} es: {resul}\n")
        continue
    elif num == 3:
        
        resul = num1*num2
        print(f"El resultado de la multiplicación de {num1} y {num2} es: {resul}\n")
        continue
    elif num == 4:
        
        resul = num1/num2
        print(f"El resultado de la división de {num1} y {num2} es: {resul}\n")
        continue
    elif num == 5:
        print("Saliendo..")
        num=salida
    else:
        print("Introduce una de las opciones")
        break