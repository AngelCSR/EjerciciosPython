import os
os.system("clear")
import os
os.system("clear")
"""
Crea una clase Robot que simule movimientos sobre un plano cartesiano (X, Y). Comienza en la posición (0,0).
• El robot puede recibir las siguientes órdenes:
    • A: avanzar hacia arriba (Y +1)
    • R: retroceder (Y -1)
    • I: moverse a la izquierda (X -1)
    • D: moverse a la derecha (X +1)
• Debe tener los métodos:
    • mueve(orden): mueve el robot según la orden individual recibida.
    • posicion_actual(): devuelve la posición actual (x, y).

Amplía el ejercicio 2 para que mueve() pueda recibir una cadena completa de movimientos, como "AADIR".

Añade los siguientes métodos:
    • historial(): devuelve todas las órdenes recibidas concatenadas.

    • volver_al_origen(): genera la secuencia de movimientos necesarios para regresar a (0,0) desde 
    la posición actual.

"""
class Robot:

    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
        self.movimientos = []

    def mueve(self,ordenes):
        for orden in ordenes:
            if(orden=="A"):
                self.y+=1
            elif(orden=="R"):
                self.y-=1
            elif(orden=="I"):
                self.x-1
            elif(orden=="D"):
                self.x+=1
            else:
                print("Introduce una orden correcta(A,R,I,D)")
            self.movimientos.append(orden)

    def posicion_actual(self):
        print(f"La posicion actual es x: {self.x} e y: {self.y}")
    
    def historial(self):
        print(f"Los movimientos realizados son {self.movimientos}")
    
    def volver_al_origen(self):
         for orden in self.movimientos:
            if(orden=="A"):
                self.y-=1
            elif(orden=="R"):
                self.y+=1
            elif(orden=="I"):
                self.x+1
            elif(orden=="D"):
                self.x-=1

r1=Robot(0,0)
r1.posicion_actual()
r1.mueve(["A","R","A","A","A"])
r1.posicion_actual()
r1.volver_al_origen()
r1.posicion_actual()
