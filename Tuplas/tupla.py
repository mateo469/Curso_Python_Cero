import os
os.system('cls' if os.name == 'nt' else 'clear')

#Aprenderemos a crear tuplas desde cero.abs
#Las tuplas en python sun Inmutables es decir no se pueden modificar, eliminar una vez declarada

#Ejemplo simple de una tupla Vacia
vacia = ()
print(f'Hola Soy una Tupla vacia: {vacia}')
#Ejemplo simple de una tupla con un solo elemento
simple= (1)
print(f'Hola soy una tupla simple: {simple}')
#Ver el tipo de dato
print(type(vacia))

#Tupla sin parentesis
tupl = 1,3,4,5,'hola'
print(tupl)

#Tupla con informacion
print('-----------------Tupla con Datos---------------------------------------------------------------------------------------')

tupla = ('Maria', 'Salome', 23, True, 1.55, 'Marcos', 23, 'Mish', ['M','F'], {'ciudad':['CDMX','Veracruz']})
#Imprimir informacion de la tupla creada
#print(tupla[1:-1])
#Imprimir la tupla usando un for
for i in tupla:
    print(i)
    print('--------------------------')

#Ver el tamaño de la tupla
longitud = len(tupla)
print(f'Tamaño de la tupla: {longitud}')

#Verificar si un elemento se encuentra en la tupla
if 'Mish' in tupla:
    print('Se encuentra en la tupla')
else:
    print('Lo siento no se encuentra en la tupla')

# posicion que se encuentra un valor de la tupla
position = tupla.index(23)
print(f'Posicion encontrada: {position}')

# contar cuantas veces se repite un elemento en la tupla
contar = tupla.count(23)
print(f'Veces repetidas {contar}')

# Ejemplo 3 de tuplas
tupla1 = (1, 2, 3, 4, 5)
tupla2 = (5, 6, 7, 8)
tupla3 = ('Mexico', 'Salome', 23, 1.67)

# desempaquetar tuplas
pais, nombre, edad, altura = tupla3
print(f'nombre: {pais}')

a, *b, c = tupla2
print(f'Resto tupla {b}')

#Desempaquetar tuplas anidadas.
dato = ('Ramses',(21,'Mexican'))
n,(age,ciudad) = dato
#Imprimir la tupla anidad
print(n)

# Concatenar tuplas
concatenar = tupla1 + tupla2 + tupla3
print('Tuplas concatenadas: ', concatenar)

#Las tuplas no se pueden modificar hay otra forma de hacerlo en convertirlas a listas
tuples = ("apple", "banana", "cherry", "Mangoes", "Kiwwi")
#Convertir mi tupla a una lista
y = list(tuples)
y.append("orange")
y.insert(0, 'pinacle')
tuples = tuple(y)
print('Tupla con elementos nuevos: ', tuples)

# Elimnar un elemento de una tupla convirtiendola en lista
tuples = ("apple", "banana", "cherry", 'chuwy', )
x = list(tuples)
x.remove("apple")
x.pop()
tuples = tuple(x)
print('------------Las tuplas no se pueden modificar, se tienen que convertir a listas--------------------')
print('Eliminacion de tuplas: ', tuples)
