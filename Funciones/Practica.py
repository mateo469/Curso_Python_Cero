#Practicas de los diferentes tipos de funciones
import os
os.system('cls')
def saludar():
    print('Hola saludos funcion 1')
saludar()

#Funciones con parametros
def parametro(pais,estado):
    print(f'Pais: {pais} : Estado: {estado}')
parametro('Mexico','Veracruz')

#Funciones con parametros por defectos
def defecto(nombre='Salome'):
    print(f'Nombre Persona: {nombre}\n')
defecto()
defecto('Estrella')

#funciones con valores de retorno
def suma(x, y):
    return x * y
resultado = suma(10,5)
print(f'Resultado de la operacion {resultado}')

#Ejemplo de funciones args
def info(nombre, *pais):
    print(f'Nombre {nombre.upper()}')
    for i in pais:
        print(f'Pais: {i.upper()}')
info('Karla Esquivel', 'Mexico', 'España', 'EUUA', 'Paris')

#Ejemplo de funciones kwargs.
def kwargs(**region):
    for a,b in region.items():
        print('Region')
        print(f'{a}: {b}')
        print('---------------------------------------------------------')
kwargs(region1='America',region2='Europa',region3='Asia',region4='Africa')

#Ejemplo 3 desempaquetar (**) un diccionario al llamar una función
def desempaquetar(nombre,edad,sexo,pais):
    print(f'Hola {nombre} tengo {edad}, año, soy {sexo} y vivo {pais}')
datos = {'nombre': 'Jessica', 'edad': 23, 'sexo': 'Femenino', 'pais': 'Guatemala'}
desempaquetar(**datos)