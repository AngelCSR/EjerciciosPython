# 1. len(variable) -> devuelve la longitud del string
texto = "Hola mundo"
print(len(texto))  
# Salida: 10

# 2. str.upper() -> convierte a mayúsculas
print(texto.upper())  
# Salida: "HOLA MUNDO"

# 3. str.lower() -> convierte a minúsculas
print("PYTHON".lower())  
# Salida: "python"

# 4. str.title() -> primera letra en mayúscula de cada palabra
print("hola mundo desde python".title())  
# Salida: "Hola Mundo Desde Python"

# 5. str.count(substring [, inicio, fin]) -> número de veces que aparece substring
print("banana".count("a"))  
# Salida: 3
print("banana".count("a", 2, 5))  
# Salida: 1  (busca entre índices 2 y 4)

# 6. str.find('d') -> índice de la primera aparición
print("madrid".find("d"))  
# Salida: 2
print("madrid".find("z"))  
# Salida: -1  (no lo encuentra)

# 7. substr in str -> True si contiene el substring
print("py" in "python")  
# Salida: True
print("java" in "python")  
# Salida: False

# 8. str.replace(old, new [, count]) -> reemplaza
print("abracadabra".replace("a", "o"))  
# Salida: "obrocodobro"
print("abracadabra".replace("a", "o", 2))  
# Salida: "obrocadabra"  (solo cambia las 2 primeras 'a')

# 9. str.isnumeric() -> True si solo hay números
print("12345".isnumeric())  
# Salida: True
print("123a".isnumeric())  
# Salida: False