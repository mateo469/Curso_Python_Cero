import os
os.system('cls')

#Aprenderemos  crear diccionario desde cero
#Primer diccionario
diccionario_Vacio = {}

print('Imprimir diccionario vacio ',diccionario_Vacio )

#Agregar elementos al diccionario
diccionario_Vacio['Nombre']=['Mateo','Camilo']
diccionario_Vacio['Edad']=[23,25]
diccionario_Vacio['Apellido']=['Montiel','Mendez']
diccionario_Vacio['Sexo']=['m','m']
print('Imprimir diccionario con valores ', diccionario_Vacio)

#Eliminar elemento de un diccionario
del diccionario_Vacio['Sexo']

#Mostrar un elemento del diccionario
print(diccionario_Vacio['Nombre'])
#Acceder a elemento cuando se desconoce el dato para que no genere error
print(diccionario_Vacio.get('Tarea'))

#Longitud del diccionario
Longitud = len(diccionario_Vacio)
print(f'Tamaño del diccionario {Longitud}')

#Acceder a los valores del diccionario
for valor in diccionario_Vacio.values():
    print('Valores ',valor)
    print('_----------------------------------')
#Acceder a las claves del diccionario
for clave in diccionario_Vacio.keys():
    print('Claves ',clave)
#Acceder a claves y valor
for x,y in diccionario_Vacio.items():
    print(x,y)
    print('-------------------------------------')

#Verificar si una clave de propiedad existe en el diccionario
if 'Nombre' in diccionario_Vacio:
    print('la clave nombre se encuentra dentro de mi diccionario llamado diccionario_vacio')
else:
    print('La clave no existe en mi diccionario')
    
#Verificar si un valor existe en el diccionario
if 'Yamileth' in diccionario_Vacio.values():
    print('El valor existe en el diccionario')
else: print('El valor no existe en el diccionario')

#Ejemplo basico de diccionarios
diccionario = {
    "nombre": "Mateo",
    "edad": 25,
    'altura': 1.55,
    "ciudad": "Huimanguillo",
    "color": ["rojo", "verde", "Amarillo"]
}

#Tamaño del diccionario creado
longitud = len(diccionario)
print(f'Tamaño del diccionario: {longitud}')

#Ordenar Diccionario
datos = {"c": 3, "a": 1, "b": 2}
# Ordenar diccionario Lista de tuplas ordenadas por valor
lista_ordenada = sorted(datos.items(), key=lambda item: item[1])
print(lista_ordenada)
# [('a', 1), ('b', 2), ('c', 3)]


#fromkeys() es una forma súper concisa de crear diccionarios en Python cuando tienes una colección de claves 
# y quieres asignarles el mismo valor.
print(diccionario.fromkeys(('nombre', 'color')))

#Ejemplo Crear un diccionario de configuración
configuracion = ['Oscuro', 'Notificaciones', 'Autoguardado']
config = dict.fromkeys(configuracion, True)
print('Diccionario de configuracion: ', config)

print('----------------------------------------------------------------')

#diccionario de listas VACÍAS con comprensión para evitar referencias compartidas
lista_claves = ['nombre', 'Apellido', 'Edad']
datos = {clave: [] for clave in lista_claves}
datos['nombre'].append('Maria')
print('diccionario con listas vacias: ', datos)

#Un diccionario desde un rango de números
numeros = (1, 4)
cuadrados = dict.fromkeys(numeros, 'Pendiente')
print('Diccionario de numeros: ', cuadrados)

print('------------Antes de clave y valor--------------------------------------------------')
#El items()método devolverá cada elemento de un diccionario, como tuplas en una lista.
clave_valor = diccionario.items()
print(clave_valor)

#Union de diccionarios
dic1 = {"a": 1, "b": 2}
dic2 = {"c": 3, "d": 4}
resultado = dic1 | dic2
print(resultado)


