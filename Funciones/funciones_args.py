#Aprenderenos acerca la funcion, args
import os
os.system('cls')
"""la sintaxis *args se utiliza en las funciones para recibir un número variable de argumentos
posicionales. Esto te permite pasar cualquier cantidad de argumentos sin tener que definirlos
todos previamente en la firma de la función.
"""
#Ejemplo basico
#Argumentos arbitrarios, *args 1
def informacion(*nombre):
    print('Hola ' + nombre[2])
informacion('Jessica', 'Fernanda', 'isabel', 'Salome', 'Karely')

#Argumentos basados ​​únicamente en palabras clave 2
def funtion(*, y):
    print(y)
funtion(y=5)

#Ejemplo 3
def suma(*cosa):
    suma=0
    cosa = list(cosa)
    cosa[2]=0
    for i in cosa:
        suma += i
    return suma
print(suma(10,13,20,20,30))

def datos(nombre,*pais):
    print(f'Nombre {nombre.upper()}')
    for city in pais:
        print(f'Pais: {city.upper()}')
datos('Karla Esquivel', 'Mexico', 'España', 'EUUA', 'Paris')