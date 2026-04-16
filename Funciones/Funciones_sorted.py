import os
os.system
"""
La función sorted() en Python sirve para ordenar cualquier secuencia (listas, tuplas, cadenas, 
diccionarios) y devuelve una nueva lista ordenada sin modificar el original. Es muy flexible 
porque permite ordenar en orden ascendente o descendente y aplicar funciones personalizadas 
para definir el criterio de ordenación.
¿Qué es sorted()?
sorted() es una función integrada (built-in) que devuelve una nueva lista ordenada a partir de un iterable.

Sintaxis básica
sorted(iterable, key=None, reverse=False)

iterable: la secuencia que quieres ordenar (lista, tupla, cadena, diccionario, etc.).

key (opcional): una función que define cómo comparar los elementos.

reverse (opcional): si es True, ordena en orden descendente.
"""
import os
os.system('cls' if os.name== 'nt' else 'clear')
#Ejemplo basico
numeros = [5, 2, 9, 1]
ordenado = sorted(numeros, reverse=True)#Ordenar ascedente y descendente
print(f'Numeros ordenados: {ordenado}')

#Ejemplo 3 Ordenar cadenas de textos
nombres = ['Mateo','Estrella','Ana','Patricia','Camila']
nombre_ordenado = sorted(nombres, reverse=False)
print(f'Datos ordenados: {nombre_ordenado}')

#Ordenar cadenas de texto por su longitud
animales = ['Perro','gato','vaca','caballo','Tigre','Zariguella','mapache','Lagarto']
animal_Ordenado = sorted(animales, key=len)
print(f'Animales Ordenados: {animal_Ordenado}')

#Ordenar datos de un diccionario
diccionario = {
    'Nombre':'Ana',
    'Apellido':'Garcia',
    'Edad':25,
    'Pais':'Mexico'
}
#Aplicar el ordenamiento del diccionario
ordenar_claves= sorted(diccionario)
print(f'Diccionario ordenado por claves: {ordenar_claves}')

#diccionario ordenado por valores
diccionario1 = {"b": 2, "a": 5, "c": 1,'d':7}
ordenar_valores = sorted(diccionario1.items(), key=lambda x: x[1])
print(f'Diccionario ordenados {ordenar_valores}\n')

#Ordenar listas de diccionarios (MUY IMPORTANTE)
personas = [
    {"nombre": "Carlos", "edad": 25},
    {"nombre": "Ana", "edad": 20},
    {"nombre": "Carlos", "edad": 30}
]

ordenado = sorted(personas, key=lambda x: x["edad"])
print(f'Ordenado por edad: {ordenado}')

#Ordenar datos por dos criterios
ordernar_criterio = sorted(personas, key=lambda y: (y["edad"], y["nombre"]))
print(f'Ordenar datos por 2 criterios: {ordernar_criterio}')

#ordenar listas ignorando mayusculas o minusculas
print(sorted(["Ana", "ana", "Carlos"], key=str.lower))
