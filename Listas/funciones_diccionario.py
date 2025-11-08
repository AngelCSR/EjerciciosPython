import os
os.system("cls")

# Diccionario base
alumno = {
    "nombre": "José Carlos",
    "edad": 22,
    "curso": "DAW"
}
print(F"Diccionario inicial: {alumno}")

# Recorrer diccionarios
for i in alumno:
   print(i)
print("------------")
for i in alumno.keys():
   print(i)
print("------------")
for i in alumno:
    print(alumno[i])
for i in alumno.values():
     print(i)
# for i in alumno.items():
#    print(i)
# print("------------")

# keys() -> Devuelve todas las claves
# print("Claves:", alumno.keys())

# values() -> Devuelve todos los valores
# print("Valores:", alumno.values())

# pop(clave) -> Elimina una clave y devuelve su valor
# edad = alumno.pop("edad")
# print(f"Después de pop('edad'): {alumno}. \n Valor eliminado: {edad}.")

# pop(clave, default) -> Si no existe, devuelve el valor por defecto
# nota = alumno.pop("nota", "No encontrada")
# print(f"Después de pop('nota','No encontrada'): {alumno}.\nValor devuelto: {nota}.")

# get(clave) --> Obtiene el valor de la clave pasada como parámetro
# edad = alumno.get("edad")
# print(f"Edad del alumno extraída con get: {edad}")

# update({clave:valor}) -> Inserta o actualiza una pareja clave-valor
# alumno.update({"aprobado":True})
# print(f"Después del update: {alumno}")

# clear() -> Vacía el diccionario
# copia_dic = alumno.copy()
# print("Antes de clear()", copia_dic)
# copia_dic.clear()
# print("Después de clear():", copia_dic)

# clave in diccionario -> Comprueba si existe una clave
# print("'nombre' en diccionario:", "nombre" in alumno.keys())
# print("'nota' en diccionario:", "nota" in alumno)

# valor in diccionario.values() -> Comprueba si existe un valor
# print(f"'José Carlos' en diccionario.values(): {'José Carlos' in alumno.values()}")
# print(f"'DAW' en diccionario.values(): {"DAW" in alumno.values()}")
# print(alumno.values())