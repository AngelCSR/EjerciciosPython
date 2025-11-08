import os
os.system("clear")
nombre=input("Dime el nombre del producto ")
precio=float(input("Introduce el precio original: "))
descuento=float(input("Introduce el porcentaje de descuento(%): "))

precioFinal=precio-(precio*descuento/100)
print(f"\n Producto: {nombre}\n Precio original: {precio:.2f}$\n Descuento aplicado: {descuento}% \n Precio final {precioFinal:.1f}$")
