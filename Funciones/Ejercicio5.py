import os
os.system("clear")



def dividir(dividendo, divisor):
    try:
        resul=dividendo/divisor
        return f"El resultado de la división es: {resul}"
    except ZeroDivisionError:
        return "No se puede dividr por 0"
try:

    divid=float(input("Introduce el dividendo: "))
    divis=float(input("Introduce el divisor: "))
    resultado=dividir(divid,divis)
except ValueError:
    print("Entrada no valida. Debes introducir numeros")