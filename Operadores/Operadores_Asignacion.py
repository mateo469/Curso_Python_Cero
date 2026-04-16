import os
os.system('cls' if os.name == 'nt' else 'clear')

"""
Los operadores de asignación en Python permiten asignar valores a variables y, además, realizar 
operaciones aritméticas o lógicas de forma abreviada. El más básico es =, pero existen variantes
 como +=, -=, *=, /=, //=, %= y **=, entre otros.
"""
a = 7
b = 2

a += b   # a = 9
print(f'Suma: {a}')
a *= b   # a = 18
print(f'MUltiplicar: {a}')
a //= b  # a = 9
print(f'division entera: {a}')
a **= b  # a = 81
print(f'Exponente: {a}')
a %= b
print(f'Modulo: {a}')
b = 10/3
print(f'Division: {b:.2f}')

