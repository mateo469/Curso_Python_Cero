"""**kwargs (abreviación de keyword arguments) permite que una función reciba un número variable de 
argumentos con nombre (clave-valor). Es útil cuando no sabes cuántos argumentos nombrados se pasarán."""

#Aprenderemos acerca de la funciones KWARGS
#Ejemplo basico
import os
os.system("cls")

def basico(**prueba):#Funciones con **args
    for clave, valor in prueba.items():
        print('dato ' + prueba['name'])
        print(f'Clave: {clave}. Valor: {valor}')
        print('--------------------------')
basico(name = 'Maria', LastName= 'Mendez', age= 22, Sex = "M", weight= 66.3, height= 1.66)

#Ejemplo 2 *args vs **kwargs combinados
def combinados(*nombres,**paises):
    print(f'Nombres: {nombres}')
    print('Regiones: ' + paises['region3'])
    for x, y in paises.items():
        print('Regiones')
        print(f'Claves: {x}. Valores: {y}')
        print('-----------------------------------------')
combinados('Salome', 'Estrella','Santiago', 'Maria', region1= 'america del sur',
          region2= 'America central', region3= 'Africa')

#Ejemplo 3 desempaquetar (**) un diccionario al llamar una función
def desempaquetar(nombre,edad,sexo,pais):
    print(f'Hola {nombre} tengo {edad}, año, soy {sexo} y vivo {pais}')
datos = {'nombre': 'Jessica', 'edad': 23, 'sexo': 'Femenino', 'pais': 'Guatemala'}
desempaquetar(**datos)