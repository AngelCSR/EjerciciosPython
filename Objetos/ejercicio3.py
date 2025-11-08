import os
os.system("clear")
import math
"""
Crea una clase Triangulo que reciba una lista con la longitud de sus 3 lados. Implementa los métodos:

• forma(): indica si es equilátero, isósceles o escaleno.

• perimetro(): suma de sus lados.

• area(): usa la fórmula de Herón para calcular el área.

• Pista: import math → método sqrt
"""

class Triangulo:

    def __init__(self,lado1,lado2,lado3):
        self.lado1=lado1
        self.lado2=lado2
        self.lado3=lado3


    def forma(self):
        if  self.lado1== self.lado2== self.lado3:
            print(f"El triangulos con los lados {self.lado1}, {self.lado2}, {self.lado3} es Equilatero")
        elif self.lado1==self.lado2 or self.lado1==self.lado3:
            print(f"El triangulos con los lados {self.lado1}, {self.lado2}, {self.lado3} es Isosceles")
        else:
            print(f"El triangulos con los lados {self.lado1}, {self.lado2}, {self.lado3} es Escaleno")
    
    def perimetro(self):
        perimetro=self.lado1+self.lado2+self.lado3
        print(f"La suma de sus lados es: {perimetro}")
    
    def area(self):
        s=(self.lado1+self.lado2+self.lado3)/2
        area=math.sqrt(s*(s-self.lado1)*(s-self.lado2)*(s-self.lado3))

        print(f"El area del triangulo es: {area}")

t_equi=Triangulo(5,5,5)
t_iso=Triangulo(5,8,5)
t_esca=Triangulo(5,7,6)

t_equi.forma()
t_equi.perimetro()
t_equi.area()

t_iso.forma()
t_iso.perimetro()
t_iso.area()

t_esca.forma()
t_esca.perimetro()
t_esca.area()





