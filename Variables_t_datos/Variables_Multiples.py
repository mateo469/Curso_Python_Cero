import os
os.system('cls')
#Aprenderemos declarar multiples variable a multiples valores
#jercicio basico, de multiples variables a un solo valor.
var1 = var2 = var3 = 'Hello'
print(var1,var2)

print('------------------Ejemplo 2------------------------')

#Multiples variables a mutiples valores
x,y,z = 'cadena',10,True
#Imprimir
print(f'Multiples variables a multiples valores {x} {y} {z}')
print(f'Acceder a una sola variable {y}')

#Desempaquetar una lista
lista = [3,4,'hola',('Jessica')]
a,b,c,d = lista
#Imprimir la lista
print(f'Imprimir la lista desempaquetada: {c}')