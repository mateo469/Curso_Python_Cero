import os
os.system('cls')
#Operador math desde cero
import math
PI = math.pi
print(f'PI: {PI}')
##Raiz cuadrada
raiz = math.sqrt(25)
print(f'Raiz cuadrada: {raiz}')
#Factorial
fact = math.factorial(5)
print(f'Factorial: {fact}')

print(math.sin(math.pi/2)) # seno de 90° → 1.0
print(math.log(100, 10))   # logaritmo base 10 → 2.0
# Valor absoluto
print(math.fabs(-7))   # 7.0

negativo = -2
decimal = 10.42442736463773

Absoluto = abs(negativo) #Convierte a positivo, 2
redondear = round(decimal, 2)#Muestrame solo 2 numeros decimales
eleva = math.ceil(decimal)
print(f'Eleva el valor hacia arriba {eleva}')
toop = math.floor(decimal)
print(f'Redondear hacia abajo {toop}')

elevar = pow(10,2)#Elevar a la potencia
maximo = max(21,2,434,553,3,9494,94994,4440499,100)#Obtiene el valor maximo de la tupla
minimo = min(21,2,434,553,3,9494,94994,4440499,100)#Obtiene el valor minimo de la tupla
print(f'absoluto: {Absoluto}')
print(f'redondear: {redondear}')
print(f'elevar: {elevar}')
print(f'Valor Maximo: {maximo}')
print(f'Valor Minimo: {minimo}')