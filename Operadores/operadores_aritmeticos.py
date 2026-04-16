import os
os.system('cls' if os.name == 'nt' else 'clear')
""""Los operadores aritméticos son símbolos que permiten realizar cálculos matemáticos básicos 
y avanzados en programación y matemáticas, como suma, resta, multiplicación, división, módulo, 
potencia y división entera. Son esenciales para construir expresiones y resolver problemas
 en cualquier lenguaje de programación. """

#Ejemplos simples de operaciones aritmeticas
def suma(a,b):
    return a + b
resultado = suma(10,5)
print(f'Resultado de la suma es: {resultado}')

#Ejemplos basicos
x = 10
y = 3
print(x + y)   # 13 SUMA
print(x - y)   # 7 RESTA
print(x * y)   # 30 MULTIPLICACION
print(x / y)   # 3.333 DIVISION
print(x % y)   # 1 MODULO
print(x ** y)  # 1000 ELEVAR AL EXPONENTE
print(x // y)  # 3 DIVISION ENTERA

"""
Explicación breve de cada operador
Suma (+): Combina dos valores. Ejemplo: 5 + 2 = 7.

Resta (-): Resta el segundo valor al primero. Ejemplo: 8 - 3 = 5.

Multiplicación ():* Multiplica dos valores. Ejemplo: 4 * 6 = 24.

División (/): Divide el primer valor entre el segundo, devolviendo un número decimal si es necesario.

Módulo (%): Devuelve el residuo de una división. Ejemplo: 10 % 3 = 1.

Exponente ():** Eleva un número a la potencia de otro. Ejemplo: 2 ** 4 = 16.

División entera (//): Devuelve solo la parte entera del cociente. Ejemplo: 10 // 3 = 3.
"""
