import os
os.system('cls')
#Aprederemos a como utilizar las funciones.
#Ejemplo simple de una funcion sn parametro
print('---------------Funciones basicas-----------------------')
def saludo():
    print('Hola bienvenidos al aprendizaje acerca de las funciones en pyhon desde cero \n')
saludo()

print('---------------------FUNCIONES CON PARAMETROS------------------------')
#Funciones con parametros
def parametro(pais,estado):
    print(f'Pais: {estado} : {pais} \n')
parametro('Mexico','Veracruz')

#FUNCIONES CON PARAMETROS POR DEFECTO
print('---------------------FUNCIONES CON PARAMETROS por defectos ------------------------')
def defecto(nombre='Mateo'):
    print(f'Nombre: {nombre}')
nombre = input('Ingrese tu nombre \n')
defecto()
defecto(nombre)

#Funciones con valores de retorno
print('---------------------FUNCIONES CON Valores de retorno------------------------')
def retorno(x,y):
    return x * y
resultado = retorno(10,5)
print(f'Resultado de la multiplicacion: {resultado}')

print('\n------------------EJEMPLOS PRACTICOS--------------')

#Ejemplo basico de auto encendido y apagado
def encender(estado):
    if estado == 1:
        print('El Auto esta encendido')
    else:
        print('El auto esta apagado')
encender(0)

#Ejemplo Crear una funcion que guarde una lista
def lista(nombres= []):
    for i in nombres:
       print(f'Hola {i.upper()}')
lista(['Luis','Pedro','Estrella'])

print('\n---------Funcion que guarda informacion en un diccionario----------')
#Funcion que guarda informacion en un diccionario
def diccionario(datos={}):
    for clave, valor in datos.items():
        print(f'{clave} {valor}\n')
diccionario({
    'Nombre':'Salome',
    'Edad':23,
    'Estado Civil':'Casada',
    'Sexo':'Masculino'
})

#Ejemplo Argumentos con palabras clave
def argumentos(nombre,apellido, edad):
    print(f'Nombre {nombre} {apellido} \nEDAD: {edad}')
argumentos(nombre='Diana',apellido='Ramirez',edad=23)