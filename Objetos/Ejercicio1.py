import os
os.system("clear")
# Este script limpia la pantalla utilizando el comando 'clear' del sistema operativo.
"""
Crea una clase Coche con las siguientes
propiedades:
    • matricula (string)
    • marca (string)
    • kilometros_recorridos (float, empieza en 0)
    • gasolina (float, empieza en 0)
Debe tener dos métodos:
    • avanzar(kms): suma kilómetros y resta
     gasolina (resta 0.1 litros por km).
    • Si no hay gasolina suficiente, mostrar el
     mensaje: "Es necesario repostar para
     recorrer la cantidad indicada de
    kilómetros".
    • repostar(litros):suma litros a la gasolina actual.
"""
class Coche:
    def __init__(self, matricula, marca, kilometros_recorridos=0.0, gasolina=0.0):
        self.matricula = matricula
        self.marca = marca
        self.kilometros_recorridos = kilometros_recorridos
        self.gasolina = gasolina

    def avanzar(self,kms):##suma kilómetros y resta gasolina (resta 0.1 litros por km)
        gasolina_necesaria= kms*0.1
        
        if self.gasolina < gasolina_necesaria:
            print(f"Es necesario repostar para recorrer la cantidad indicada de kilómetros")
            
        else:
            print(f"En marcha")
            self.gasolina-=gasolina_necesaria
            self.kilometros_recorridos += kms
            print(f"El coche ha recorrido {kms} kilometros mas. Y ha consumido {gasolina_necesaria} litros en este trayecto")
            

    
    def repostar(self, litros):
        self.gasolina+=litros
        print(f"Has repostado")
        print(f"El coche ha repostado {litros} y tine un total de {c1.gasolina} litros de gasolina")
    

c1= Coche(123456,"bmv",0.0,0.0)
c1.repostar(30)
c1.avanzar(300)
c1.repostar(40)
c1.avanzar(150)
print(f"Kms totales {c1.kilometros_recorridos}")
c1.avanzar(70)
print(f"gasolina  actual del coche: {c1.gasolina}")





        
