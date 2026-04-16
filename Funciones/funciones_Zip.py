import os
os.system('cls')
"""""
La función zip() en Python se usa para agrupar elementos de varios iterables (listas, tuplas, cadenas, etc.) 
en tuplas. Cada tupla contendrá los elementos que ocupan la misma posición en cada iterable.
SINTAXIS:
zip(iterable1, iterable2, ...)
"""
#Ejemplo Basico con diferentes longitudes
a = [1,2,3,4,5,6]
b = ['a','b','c','d']
for x,y in zip(a,b):
    print(x, y)
    print('----------------------')

#Ejemplo 2 Funcion zip a listas
name_user= ['Mateo', 'Mar', 'Ana']
contra = ['hola21', 'mar323', 'jjf']
usuario = list(zip(name_user, contra))
print(usuario)
print('------------------------------------------\n')

#zip() con un argumento Como cabría esperar, dado que zip está definido para un número arbitrario de 
#parámetros de entrada, es posible también posible usar un único valor. El resultado son tuplas de un elemento.
elemento1 = [1,2,3,4,'p']
uno = list(zip(elemento1))
print(f'Zip con 1 solo elemento;  {uno}')

#INTERMEDIO
#Ejemplo 1 de diccionario
claves = ["nombre", "edad", "pais"]
valores = ["Ana", 22, "México"]

diccionario = dict(zip(claves, valores))
print(diccionario)

#Ejemplo 3 funciones zip devolviendo un diccionario
nombre = ['Mateo','Estrella','Mar']
edad = [25,28,26]
sexo = ['Masculino','Femenino','Femenino']
# Creamos un diccionario con subdiccionarios
diccionario = {n: {'Edad': e, 'Sexo': s} for n, e, s in zip(nombre, edad, sexo)}
#Imprimir el diccionario generado en un for
for nombres, datos in diccionario.items():
    print(f'Nombre: {nombres}, Edad: {datos["Edad"]}, Sexo: {datos["Sexo"]}')
    print('---------------------------------------------------------')

#Índice + valor (alternativa a enumerate)
palabras = ['a','b','c','d','e']
for i,v in zip(range(len(palabras)),palabras):
    print(f'{i} {v}')

#Transponer matrices (MUY común)
matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]
transpuesta = list(zip(*matriz))
print(transpuesta)

#Combinar múltiples listas
a = [1, 2, 3]
b = ['a', 'b', 'c']
c = [True, False, True]
combinado = list(zip(a,b,c))
print(f'{combinado} \n')

#Ejemplo 4 #zip() con n argumentos
#Ya hemos visto el uso de zip con dos listas, pero dado que está definida como zip(*iterables), 
# es posible pasar un número arbitrario de iterables como entrada.
numeros = [1, 2]
espanol = ["Uno", "Dos"]
ingles = ["One", "Two"]
frances = ["Un", "Deux"]
for n,e,i,f in zip(numeros,espanol,ingles,frances):
    print(f'Numero {n} español {e} ingles {i} frances {f}')
    print('-----------------------------------------')

#Avanzado
#Ejemplo 📌 Desempaquetar con zip(*) Podemos separar listas que fueron combinadas:
pares = [(1, 'a'), (2, 'b'), (3, 'c')]
numero, letras = zip(*pares)
print(numero)
print(letras) 

#zip() con diccionarios
#Hasta ahora nos hemos limitado a usar zip con listas, pero la función está definida para cualquier 
# clase iterable. Por lo tanto podemos usarla también con diccionarios.
es = {'1': 'Uno', '2': 'Dos', '3': 'Tres'}
eng = {'1': 'One', '2': 'Two', '3': 'Three'}
for (k1,v1),(k2,v2) in zip(es.items(),eng.items()):
    print(k1, v1, v2)
    print('---------------------------------------')

#Ordenar estructuras relacionadas
nombres = ["Ana", "Luis", "Carlos"]
edades = [30, 20, 25]
ordenado = sorted(zip(edades, nombres))
print(ordenado)

#Suma vectorial (estilo ciencia de datos)
v1 = [1, 2, 3]
v2 = [4, 5, 6]
suma = [x + y for x,y in zip(v1,v2)]
print(f'Resultado de la suma: {suma}')