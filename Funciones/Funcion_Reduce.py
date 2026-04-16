"""""
La función reduce() en Python sirve para reducir una secuencia de elementos a un solo valor, aplicando 
una función de manera acumulativa. Se encuentra en el módulo functools, así que primero debes importarla:

Sintaxis: from functools import reduce
reduce(funcion, iterable[, valor_inicial])

🧠 ¿Cómo funciona?
reduce(función, iterable) toma los dos primeros elementos del iterable, aplica la función, luego toma 
ese resultado y lo combina con el siguiente elemento, y así sucesivamente hasta obtener un único valor.

⚠️ Consideraciones
En Python 3, reduce() no está disponible por defecto, por eso se importa desde functools.
Si el iterable está vacío y no se proporciona un valor inicial, lanza una excepción.
La función que se pasa debe aceptar exactamente dos argumentos.
"""
import os
os.system('cls')

from functools import reduce
import operator

#Ejemplos basicos 
nums = [1, 2, 3, 4]
resultado = reduce(operator.add, nums)
print(resultado)  # 10

#Ejemplo 2
numeros = [3,55,2,6,6,2]
def sumar(x,y):
    return x + y
    #Aplicar la funcion reduce
#reducir = reduce(lambda a,b: a+b,numeros)#Forma basica
reducir = reduce(sumar,numeros)
print(f'Primer ejercicio: {reducir}\n')

#Ejemplo de contatenar letras a palabras
letras =['P','Y','T','H','O','N']
#Aplicar la funcion reduce
palabra = reduce(lambda a,b: a+b, letras)
print(f'Imprimir la Palabra: {palabra}\n')

#Ejemplo reduce, de un factorial de numeros
def factorial(n):
    if n == 0:
        return 1
    else:
        return reduce(lambda x, y: x * y, range(1, n + 1))
print(f'Forma 1 del factorial: {factorial(5)}')
    
#Factorial sin usar funcion
factorial1 = [5,4,3, 2, 1]
resultado1 = reduce(lambda a, b: a * b, factorial1)
print(f'Forma 2 del factorial: {resultado1}\n')

#Procesamiento de estructuras complejas: con diccionario
datos = [{"precio": 10}, {"precio": 20}, {"precio": 30}]
total = reduce(lambda ac,p: ac + p['precio'], datos,0)
print(total)

#Ejemplo de reduce concatenando una lista de cadenas
cadenas = ['Python', 'es', 'genial', 'y', 'divertido', 'para', 'aprender', 'Programacion']
#concatenar_cadenas = reduce(lambda d, f: d+ ' ' + f, cadenas)
def concatenar_cadenas(x, y):
    return x + ' ' + y
concatenadas = reduce(concatenar_cadenas, cadenas)
print('Cadena concatenada: ', concatenadas)

#Reducciones personalizadas (ejemplo: máximo absoluto):
valores = [-10, 5, -20, 15]
max_abs = reduce(lambda x,y: x if abs(x) > abs(y) else y, valores)
print(max_abs)

#Ejemplo de reduce de una lista de tuplas
tuplas = [(1,4), (3, 2)]
#crear la funcion 
def suma_tupla(a,b):
    return a[0] + b[0], a[1] + b[1]
#Resultado de la suma de tuplas
tupla_sum = reduce(suma_tupla,tuplas)
print(f"Resultado de la suma tupla: {tupla_sum}")