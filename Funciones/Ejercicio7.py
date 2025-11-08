import os
os.system("clear")

usuarios={
    "abellan":{
        "nombre":"Alberto",
        "apellido":"Abellán",
        "password":"123123"
    },
    "root":{
        "nombre":"Super",
        "apellido":"Administrador",
        "password":"good"
    },
    "bcamela":{
        "nombre":"Benito",
        "apellido":"Camela",
        "password":"flauta"
    }
}
class ErrorCont(Exception):
    pass
i=0

def login(diccionario,usuario,clave):
     
     try:

        if usuario in diccionario.keys():
            if clave == diccionario[usuario]["password"]:

                nombre=diccionario[usuario]["nombre"]
                ape=diccionario[usuario]["apellido"]
                print(f"El Usuario {nombre} {ape} ha iniciado sesión correctamente")
                return True
                
            else:
                raise ValueError (f"Contraseña {clave} incorrecta")
                    
        else:
                print(f"Usuario {usuario} Incorrecto")
                return False
     except KeyError:
          print(f"El usuario no existe")
          return False

for i in range(3):
    usu = input("Introduce el nombre de usuario: ")
    pasword = input("Introduce la contraseña: ")
    if login(usuarios, usu, pasword):
        print("¡Login exitoso!")
        break  # Salimos del bucle si acierta(cuando la funcion devuelve true)
else:
    print("Has agotado los intentos.")
    
