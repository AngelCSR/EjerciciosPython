# Pyton
import os
os.system("clear")

con="querty"
for i in range(3):
    contrasena=input("Introduce la contraseña: \n")
    if (contrasena == con):
        print("Acceso concedido")
        break
    else:
        print("Contraseña Incorrecta")
else:
    print("Demasiados intentos.Borrando cuenta")

#mensaje="Acceso bloqueado"
#for i in range(3):
#    contrasena=input("Introduce la contraseña: \n")
#   if (contrasena != con):
#        print("Contraseña incorrecta")
#       
#    else:
#        mensaje="Iniciar sesion"
#        break
#
#    print(mensaje)
#


       

    
