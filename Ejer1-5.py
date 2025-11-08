nombre=input("Introduce ru nombre: ")
horas=float(input("Introduce horas trabajadas "))
precioHora=float(input("Introduce el precio pro hora: "))

print(f"\n{nombre}, si trabajas {horas} horas a {precioHora}$/hora, ganaras {(horas*4*precioHora):.2f}$ al mes")