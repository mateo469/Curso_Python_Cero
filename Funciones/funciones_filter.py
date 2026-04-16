import os
os.system('cls')
#FUNCION FILTER DESDE CERO
"""
¿Qué es filter() en Python?
filter() es una función que toma una función y una colección (lista, tupla, etc.) y devuelve solo los 
elementos que cumplen una condición.
🧠 Sintaxis
python.
filter(función, iterable)
función: devuelve True o False para cada elemento.
iterable: puede ser una lista, tupla, conjunto, etc.

🧪 ¿Cuándo usar filter()?
Cuando necesitas filtrar datos grandes sin crear una nueva lista innecesariamente.
Cuando ya tienes una función definida para evaluar los elementos.
Cuando quieres encadenar operaciones como filter() + map() para transformar y filtrar al mismo tiempo.
"""
#EJEMPLOS Basicos
numeros = [1, 5, 8, 6, 15, 20, 25, 45, 50, 54, 63, 70, 87, 88, 90, 95, 100]

def par(numeros):
    return numeros % 2==0
def impar(numeros):
    return numeros % 2!=0

num_par = list(filter(par, numeros))
num_impar = list(filter(impar, numeros))
print(f'Numeros Pares: {num_par}\n Numeros Impares: {num_impar}\n')

#Version usando lambda
espar = list(filter(lambda n: n % 2==0, numeros))
print(f'Resultado de numeros pares: {espar}\n')

#Ejemplo 2 buscar las edades mayores a 18 años y menores a 18 en una lista, utilizando funcion y filter.
def es_mayor_edad(edad):
    return edad >= 18
def menor_edad(edad):
    return edad < 18
edades = [ 10, 15, 18, 22, 33, 35, 40, 50, 55, 60, 66, 70, 80, 90, 100]
mayores = list(filter(es_mayor_edad, edades))
menor = list(filter(menor_edad, edades))
print(f'Mayor de edad: {mayores} \n Menores de edad: {menor}')

#Ejemplo de filtrar personas mayores a 18 años
def mayor_edad(datos):
    return datos[1] >=18
#Listas de amigos
amigos = [('Mario', 17),
          ('Sol', 14),
          ('Ana', 34),
          ('Barbara', 21),
          ('Atocha', 19)]
#Realizar la Operacion
esMayor = list(filter(mayor_edad,amigos))
print(f"Imprimir personas Mayores de edad: {esMayor}\n")

#Filtrar datos de un diccionario personas mayores a 18 años
personas = [
    {"nombre": "Ana", "edad": 17},
    {"nombre": "Luis", "edad": 22},
    {"nombre": "Sofia", "edad": 30},
]
adultos = list(filter(lambda p: p["edad"] >= 18, personas))
print(f'Personas mayores de 18 Años: {adultos}\n')

#Filtrar palabras por su longitud
palabras = ['Java','C++','C#','Python','JavaScript','Pascal']
longitud = list(filter(lambda p: len(p) < 5, palabras))
#Imprimir resultado de la operacion
print(f'Palabras filtradas: {longitud}\n')

#Quitar datos vacios
palabras = ["hola", "", "python", "", "AI"]
resultado = list(filter(None, palabras))
print(f'Datos Limpios: {resultado}\n')

#Proyecto Final: Sistema de filtrado de productos en stock 
# Imagina que tenemos un catálogo de productos y queremos filtrar los que están 
# disponibles y además cuestan menos de 500.
productos = [
    {"nombre": "Laptop", "precio": 1200, "stock": 5},
    {"nombre": "Mouse", "precio": 150, "stock": 0},
    {"nombre": "Teclado", "precio": 300, "stock": 10},
    {"nombre": "Monitor", "precio": 800, "stock": 2},
    {"nombre": "USB", "precio": 100, "stock": 50}
]

# Filtrar productos con stock > 0 y precio < 500
disponibles = filter(lambda p: p['stock'] > 0 and p["precio"] <=500, productos)
print("Productos diponibles y economicos")
#Imprimir la informacion usando un for
for prod in disponibles:
    print(f"- {prod['nombre']} (${prod['precio']})\n")

#Validar Correos electronicos
emails = [
    "test@gmail.com",
    "usuario.com",
    "hola@yahoo.com"]
validar = list(filter(lambda e: "@" in e, emails))
print(f'Correos Validados: {validar}\n')

#Filtrar numeros positivos
def es_positivo(n):
    return n > 0
numeros = [-3, 5, -1, 8, 0]
positivo = list(filter(es_positivo,numeros))
print(f"Numeros Positivos {positivo}")