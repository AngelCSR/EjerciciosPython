# Pyton
import os
os.system("clear")
frase=input("introduce una frase: \n")
letra=input("Introduce una letra: \n")
i=0
for c in frase:
    if(c.lower == letra.lower):
        i+=1
       
print(f"La letra {letra} a aparecido {i} veces")  
    