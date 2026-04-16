#Modulos desde cero
import os
os.system('cls')

"""
Los módulos en Python son simplemente archivos con extensión .py que contienen código (funciones, 
variables o clases) diseñado para ser reutilizado en otros programas. Su objetivo principal 
es organizar proyectos grandes en partes más pequeñas y manejables. 
"""
#Ejemplo basico
#suma
def suma(x,y):
    return x + y
#resta 
def resta(x,y):
    return x - y
#mutiplicar
def multiplicar(x,y):
    return x * y
#dividir
def dividir(x,y):
    res_div = x / y
    print(f'Resultado de la divicion: {res_div}')
#Modulo
def mod(x,y):
    return x % y
#divicion entera
def div_entera(x,y):
    return x // y
#elevar
def elevar(x,y):
    result_elevar = x**y
    print(f'Resultado de elevar: {result_elevar}')

def saludar():
    print('Bienvenidos a aprender modulos desde cero en python')

#funciones con parametros,
def info(pais,estado,apellido,nombre):
    print(f'Datos personales: {nombre} {apellido}\nPais: {pais}\nEstado: {estado}')
nombre= input('Ingrese su nombre: ')
apellido = input('Ingrese su apellido: ')
pais = input('Ingrese el nombre del pais donde vive: ')
estado = input('Ingrese el nombre del estado: ')
print('--------------------------------------\n')

