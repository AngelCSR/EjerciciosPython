import os
os.system("cls")

alumnos = ["Pedro", "Javier", "Melody", "Andrés", "Cosmin"]
print(f"Lista inicial: {alumnos}")

# append -> Inserta al final
# alumnos.append("Adrián")
# print("Después de append('Adrián'):", alumnos)

# insert -> Inserta en una posición concreta
alumnos.insert(2, "Diego")
print("Después de insert(2, 'Diego'):", alumnos)

# remove -> Elimina la primera aparición del valor
# alumnos.remove("Diego")
# print(f"Después de remove('Diego'): {alumnos}")

# pop -> Elimina el último elemento
# alumnos.pop()
# print("Después de pop():", alumnos)

# pop con índice -> Elimina el elemento en la posición indicada
# alumnos.pop(2)  # elimina el tercero (índice 2)
# print("Después de pop(2):", alumnos)

# copy -> Realiza una copia independiente
# copia = alumnos.copy()
# print(f"Después de hacer una copia: {copia}")

# clear -> Elimina todos los elementos
# copia.clear()
# print("Después de clear():", copia)

# index -> Devuelve la posición de un elemento
# alumnos.append("Ángel")
# print("Lista actual:", alumnos)
# print(f"Índice de 'Ángel': {alumnos.index("Ángel")}")

# sort -> Ordena la lista (siempre que se pueda ordenar)
# alumnos.sort()
# print("Después de sort():", alumnos)

# sorted -> Hace una copia ordenada
# desordenada = ["Pedro", "Javier", "Melody"]
# ordenada = sorted(desordenada)
# print("Lista original:", desordenada)
# print("Con sorted():", ordenada)

# reverse -> Invierte el orden
# print(F"Antes de reverse(): {alumnos}")
# alumnos.reverse()
# print("Después de reverse():", alumnos)

# extend -> Fusiona listas
# otros = ["Beatriz", "Basilio"]
# alumnos.extend(otros)
# print("Después de extend(otros):", alumnos)