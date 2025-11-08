import os
os.system("clear")

def saludar(nombre):
    """La función muestra el nombre que se ha pasado como parámetro junto con un saludo."""
    print(f"Hola, {nombre}")

    
nombre=input("Introduce tu nombre: ")

saludar(nombre)