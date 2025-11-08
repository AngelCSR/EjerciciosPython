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

"""
class Robot:

    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
   
    def mueve(self,orden):
        ordenes = ["A","R","I","D"]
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
    
    def posicion_actual(self):
        print(f"La posicion actual es x: {self.x} e y: {self.y}")
r1= Robot(100,50)
r1.posicion_actual()
r1.mueve("A")
r1.posicion_actual()
r1.mueve("R")
r1.posicion_actual()
r1.mueve("I")
r1.posicion_actual()
r1.mueve("D")
r1.posicion_actual()

        