#Ejercicio practico aplicando lo aprendido de las funciones lambda
#Funcion lambda basico de una suma de numeros
def sumar(a,b):
    return a + b
res = sumar(3,12)
print(res) #FUNCION NORMAL

#Aplicando lamda
mensaje = lambda nombre: f'Hola {nombre} como estas\n'
print(mensaje('Elizabeth'))

#Ejemplo de suma de dos numeros
suma = lambda a,b: a + b
print('Resultado de la suma:',suma(10,8))
print('----------------------------------------\n')

#map
def cuadrado(x):
    return x ** 2
numeros = [1,2,3,4,5]
resultado1 = list(map(cuadrado,numeros))
print(f'Resultado de la funcion map ; {resultado1}\n')

#Ejemplo 2 convercion de textos a mayusculas
def mayuscula(n):
    return n.upper()
textos = ['hola','teresa','estrella','naomi','yamileth']
convertir = list(map(mayuscula,textos))
print(f'Textos en mayusculas: {convertir}\n')

#sorted
#Ejemplo ordenar nombres de la a-z
nombres = ['Mateo','Estrella','Ana','Patricia','Camila']
nom_ordenado = sorted(nombres, reverse=False)
print(f'Nombres ordenados: {nom_ordenado}\n')
#Ordenar nombres por el tamaño
order_longitud = sorted(nom_ordenado, key=len)
print(f'Nombres ordenado por su longitud: {order_longitud}')

#Ordenar datos de una lista de diccionario
personas = [
    {"nombre": "Carlos", "edad": 25},
    {"nombre": "Ana", "edad": 20},
    {"nombre": "Carlos", "edad": 30}
]
ordenado = sorted(personas, key=lambda p: p['nombre'])
print(f'Lista de diccionario ordenado: {ordenado}\n')

#FILTER
#Ejemplo basico de filtrar numeros pares e impares
def par(n):
    return  n % 2==0
def impar(n):
    return n % 2!=0
numeros = [1, 5, 8, 6, 15, 20, 25, 45, 50, 54, 63, 70,100]
pares = list(filter(par,numeros))
impares = list(filter(impar, numeros))
print(f'Numeros Pares: {pares}\nNumeros impares: {impares}\n')

#Fitrar datos de tipo correo
correo = ['holamund@gmail.com',
'estrella_garcia97','montes972012@gmail.com',
'garcia97@gmail.com']
correo_valido = list(filter(lambda e: '@' in e, correo))
print(f'Correos validos: {correo_valido}')

#filtrar valores que no sean nulos
#Quitar datos vacios
palabras = ["hola", "", "python", "", "AI"]
resultado = list(filter(None, palabras))
print(f'Datos Limpios: {resultado}\n')

#Ejemplo de la funcion zip
list1 = ['a','b','c','d']
list2 = [1,2,3,4]
#Imprimir usando un for
for x,y in zip(list1,list2):
    print(f'Funcion zip: {x} {y}')

