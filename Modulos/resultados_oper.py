import os
os.system('cls')

#Importaremos el modulo donde tenemos la operacion
from operaciones import *

#Imprimir los resultados de mi modulo operaciones
saludar()
#suma
print(f'Resultado de la suma: {suma(10,4)}')
#resta
print(f'Resultado de la resta: {resta(21,4)}')
#multiplicar
print(f'Resultado de la Mutiplicacion: {multiplicar(10,4)}')
#dividir
dividir(20,3)
#modulo
print(f'Resultado del modulo: {mod(10,4)}')
#divicion entera
print(f'Divicion entera: {div_entera(10,3)}')
#saludar
print(suma(10,4))
#Elevar
elevar(5,3)

#funciones con parametros
info(pais,estado,apellido,nombre)