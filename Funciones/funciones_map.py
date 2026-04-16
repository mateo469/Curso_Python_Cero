import os
os.system('cls')
#Funciones map
"""La función map() en Python es una herramienta poderosa y elegante para aplicar una operación a cada elemento de 
una secuencia (como una lista), sin necesidad de escribir bucles manualmente. Te sirve para transformar datos
de manera concisa.

🔍 ¿Qué hace map()?
Aplica una función a cada elemento de un iterable (como una lista o una tupla) y devuelve un objeto de tipo 
map, que puedes convertir fácilmente en lista, set, etc.
¿Cómo funciona?
La sintaxis básica es:
map(función, iterable)

Función: Lo que quieres que se le haga a cada dato (puede ser una función propia o una función lambda).
Iterable: La colección de datos (lista, tupla, etc.) que quieres transformar.
"""
#Ejemplo basico de una lista de numeros
lista = [1, 2, 3, 4, 5, 6] # elevar a la potencia
resultado = list(map(lambda x: x ** 2,lista))
print(f'Resultado del ejemplo 1: {resultado}\n')

# map forma 2 de multiplicr o elevar a la potencia
numeros = [1,2,3,4,5]
def cuadrado(n):
    return n ** 2
respuesta = list(map(cuadrado,numeros))
print(f'Resultado del cuadrado {respuesta}\n')

#Ejemplo 2 de mutiplicacion usando una sola linea
num = [10,15,20,30]
# Multiplicar cada número por 2 en una sola línea
resultado2 = list(map(lambda a: a * 2, num))
print(f'Resultado Mutiplicacion: {resultado2}\n')

#Ejemplo de resta
def restar(a,b):
    return a - b
x1 =[10,22,33,44,55,66]
x2= [5,10,5,20,32,40]
#Aplicar la funcion creada a map
resultado1 = list(map(restar,x1,x2))
print(f'Imprimir resultado: {resultado1}\n')

#Convertir textos a mayúsculas:
def mayuscula(m):
    return m.upper()
palabras = ["hola", "python", "map"]
resultado3 = list(map(mayuscula,palabras))
print(f'Palabras Mayusculas: {resultado3}\n -------------------------------')

#Ejemplo de sumar elementos de dos listas
def sumar(a1,b1):
    return a1 + b1
    #Crear las dos Variables donde se van a guardar las listas
lista1 = [4,5,6,10]
lista2 = [5,1,10,20]
#suma_lista = list(map(lambda a1,b1: a1 + b1, lista1,lista2))Forma1
#Forma 2
suma_lista = list(map(sumar,lista1,lista2))
print(f'Resultado de la suma de dos Listas: {suma_lista}\n')

#Convertir strings a enteros
numeros = ["1", "2", "3"]
convertir = list(map(int,numeros))
print(f'Resultado de la Convercion: {convertir}\n')

#Ejemplo de contar la longitud de palabras
datos = ['Python','C#','Java','Php']
longitud = list(map(len,datos))
#Imprimit informacion
print(f'Longitud de palabras: {longitud}\n')

#################################################
print('-------------------------NIVEL INTERMEDIO----------------------------\n')
#Ejemplo 1 de ventas de autos de una agencia de carros, con descuentos incluidos
def descuentos(lista_auto):
    precio = lista_auto[1]
    return precio-(precio * 0.07)
lista_auto = [['Toyota', 700000], 
              ['Nissan NP300',390000], 
              ['Chevrolet',450000], 
              ['Jetta', 500000]]

precio_descuento= list(map(descuentos,lista_auto))
for (nombres, precio_original), precio_descuento in zip(lista_auto,precio_descuento):
    print(f'Nombre: {nombres}')
    print(f'Precio Descuento: {precio_descuento}')
    print(f'Precio Original: {precio_original}')

 #Extraer datos de un diccionario
personas = [
    {"nombre": "Ana", "edad": 20},
    {"nombre": "Luis", "edad": 25},
    {"nombre": "Sofia", "edad": 30}
]

print('\n')
nombr = list(map(lambda p: p['nombre'], personas))
print(f'Diccionario Extraido: {nombr}\n')

#NIVEL AVANZADO

#Ejemplo de una tienda de ropas usando la funcion map
def descuento_precio(tienda):
    precio_real= tienda[1]
    return precio_real * 0.90
tienda_ropa = (['Pantalon', 20],
          ['Camisa', 50],
          ['zapatos', 40],
          ['calzatas', 10],
          )
comprar = list(map(descuento_precio, tienda_ropa))
#imprimir el resultado usando un for
for (producto, prec_original), precio_euro in zip(tienda_ropa,comprar):
    print(f'Nombre del Producto: {producto} {prec_original} Con Precio descuento: {precio_euro:.2f}')

#Ejemplo sin usar la funcion normal
autos = [
    ['Toyota Yaris', 19000],
    ['Honda Accord', 32000],
    ['Tesla Model 3', 45000],
]
precios_desc = list(map(lambda auto: auto[1] * 0.88, autos))
for (modelo, precio_original), precio_desc in zip(autos, precios_desc):
    print(f'\n{modelo}: ${precio_original} -> ${precio_desc}')
