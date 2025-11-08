nota1=float(input("Dime la primera nota: "))
nota2=float(input("Dime la segunda nota: "))
nota3=float(input("Dime la tercera nota: "))
media=(nota1+nota2+nota3)/3
print(f"Media: {media:.2f}")
if media <5:
     print(f"Suspenso: media de {media:.2f}")
if media <7:
     print(f"Bien: media de {media:.2f}")
if(media>=7 and media<9):
    print(f"Notable: media: {media:.2f}")

if(media>=9 and media<10):
    print(f"Sobresaliente: media: {media:.2f}")#
