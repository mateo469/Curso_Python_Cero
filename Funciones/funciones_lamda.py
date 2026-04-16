import os
os.system('cls')
#FUNCIONES LAMBDA DESDE CERO
#son funciones anonimas y se pueden asignar a una variable
"""Las funciones lambda en Python son funciones anónimas, pequeñas y rápidas que se crean en una sola línea. 
Se usan cuando necesitas una función simple sin definirla formalmente con def."""
#Sintaxis: lambda argumentos: expresión
# lambda argumentos: expresión

#Ejemplo simple
mensaje = lambda : 'Hola Funcion lambda'
print(f'Mensaje: {mensaje()}')
print('----------------------------------------\n')

#Ejemplo 2
saludar = lambda nombre: f'Hola {nombre}'
print(saludar('Salome'))
print('--------------------------------------------------------------------------------\n')

#Mostrar nombre completo 
nombre_completo = lambda name,apellido,edad,sexo: f'Nombre Completo: {name} {apellido} {edad} {sexo}'
print(nombre_completo('Estrella Anahi', 'Alvarez Garcia',28,'Mujer\n'))
print('----------------------------------------\n')

#Ejemplo de suma de dos numeros
suma = lambda a,b: a + b
print('Resultado de la suma:',suma(10,5))
print('----------------------------------------\n')

#Ejemplo de verificar la edad 
edad = int(input('Ingresa tu edad '))
mayor = lambda edad: 'Mayor de edad' if edad >=18 else 'Meno de edad'
print(mayor(edad))
print('----------------------------------------\n')

#Ejemplo de multiplicacion
multiplicar = lambda x: x * 5
print(multiplicar(20))
print('----------------------------------------\n')

#Ejemplo Elevar un número al cuadrado
def elevar(x):#Duncion tradicional
    return x**2
#Forma 2 usando lambda
cuadrado = lambda numero : numero ** 2
print(cuadrado(5))
print('----------------------------------------\n')

#ejemplo 6 Ordenar una lista de tuplas por el segundo elemento
lista = [('Juan', 25), 
         ('Maria', 21), 
         ('Ariana', 23), 
         ('Pedro', 19)]
ordenar = sorted(lista, key=lambda E: E[1])
print(f'Lista Ordenadas: {ordenar}')
print('---------------------------------------\n')

#Ejemplo 8 ordenar la listas de diccionarios
lista_diccionario = [{'Nombre': 'valentin', 'edad': 25}, {'Nombre': 'Salome', 'edad': 24}, 
                     {'Nombre': 'Beronica', 'edad': 22}, {'Nombre': 'Camila', 'edad': 25}]
ordenar_diccionario = sorted(lista_diccionario, key=lambda L: L['Nombre'])
for persona in ordenar_diccionario:
    print(persona['Nombre'], persona['edad'])
print('----------------------------------------\n')

#Ejemplo de ordenamiento
alumnos = [('Mario', 'A', 23),
           ('Sol', 'B', 18),
           ('Esther', 'D', 32),
           ('Yamileth', 'M', 27)]
#Realizar el ordenamiento
nota = lambda tupla: tupla[2]
alumno1 = sorted(alumnos, key=nota)
print(f'Ordenamiento: {alumno1}')
print('----------------------------------------\n')


#Ejemplo 10 usando funcion lambda con filter edades mayores de edad y menores de edad
edades = [12, 15, 16, 18, 22, 33, 45, 50, 60, 70, 80, 90, 100]
mayor = list(filter(lambda x: x  >= 18, edades))
menor = list(filter(lambda x: x  < 18, edades))
print(f'Mayores de edad: {mayor}')
print(f'Menores de edad: {menor}\n')
print('----------------------------------------\n')

#Ejemplo mostra la lista de  numeros pares, impares, usando filter
numeros = [1,2,3,4,5,6,7,8,9,10,12,15,17,20]
par = list(filter(lambda y: y % 2== 0, numeros))
impar = list(filter(lambda y: y % 2!=0, numeros))
print(f'Numeros Pares: {par} \n Numeros Impares: {impar}\n')

#Lambda con condicionales
es_par = lambda x: "Par" if x % 2 == 0 else "Impar"
print(es_par(7))  # Impar
print(es_par(10)) # Par

# Convertir a mayúsculas
nombres = ["ana", "juan", "maria"]
mayusculas = list(map(lambda nombre: nombre.upper(), nombres))
print(mayusculas)  # ['ANA', 'JUAN', 'MARIA']

# Ordenar listas con criterio personalizado
personas = [
    {"nombre": "Ana", "edad": 25},
    {"nombre": "Juan", "edad": 30},
    {"nombre": "María", "edad": 22}
]
#Ordenadas por nombres
ordenadas_nombre = sorted(personas,key=lambda persona: persona['nombre'])
print(ordenadas_nombre)
#Ordenadas por edad 
ordenadas = sorted(personas, key=lambda persona: persona["edad"])
print(ordenadas)

#Ordenamiento complejo
# Ordenar una lista de tuplas por el segundo elemento
puntos = [(1, 5), (3, 2), (2, 8), (4, 1)]

# Solución
ordenados = sorted(puntos, key=lambda punto: punto[1])
print("Ordenados por segundo elemento:", ordenados)
# Resultado: [(4, 1), (3, 2), (1, 5), (2, 8)]

#Ordenar por longitud
# Ordenar palabras por su longitud (de menor a mayor)
palabras = ["Python", "Java", "JavaScript", "C", "Ruby"]
palabras_Ordenadas = sorted(palabras, key=lambda p: len(p))
#Imprimir resultados
print(f'Palabras Ordenadas: {palabras_Ordenadas}')

#Pipeline funcional
nums = [3, 7, 10, 15, 20]
#Haz en una sola expresión:
# números pares multiplicar por 10 ordenar descendente
resultado = sorted(map(lambda x: x*10, filter(lambda x: x % 2==0, nums)),reverse=True)
#Imprimir Resultado
print(f'Resultado de la operacion: {resultado}')

#Ordenamiento múltiple
personas = [
    ("Ana", 25),
    ("Luis", 23),
    ("Carlos", 20)
]
ordenadas = sorted(personas, key=lambda x: (x[0], x[1]))
print(ordenadas)