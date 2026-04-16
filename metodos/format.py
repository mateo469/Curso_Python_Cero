#Metodo format desde cero a un nivel avanzado
import os
os.system('cls' if os.name == 'nt' else 'clear')
"""El método format() en Python se utiliza para formatear cadenas de texto de una manera flexible 
y legible. Permite insertar valores dentro de una cadena mediante llaves {} como marcadores de posición.
"""

#Ejemplo basico del metodo format
var1 = 'como'
var2 = 'bien'
resultado = 'Hola {} estas {}\n'.format(var1,var2)
#Imprimir el resultado
print(resultado)
#Resultado invertido
print('Hola {1} estas {0}\n'.format(var1,var2))
#Forma 3 de realizar la operacion
print('Hola {x1} como estas {x2} {x3}\n'.format(x1='Sofia',x2='bien',x3=25))

#Ejemplo de espaciado de espacios
nombre = 'Maria'
print('Hola me llamo {}'.format(nombre)) #Hola me llamo Maria
#Genera espacios vacios
print('Hola me llamo {:10}. gusto'.format(nombre)) #Hola me llamo Maria           gusto
#Genera 10 espacios anterior
print('Hola me llamo {:>10} gusto\n'.format(nombre)) #Hola me llamo 

#Ejemplo del metodo format con numeros
numero = 12.34355533
print(f'Forma normal. {numero}\n')
#Quitar decimales
print('reducir decimales: {:.2f}\n'.format(numero))#Con 2 decimales

#Ejemplo devolver diferentes tipos de numeros
num = 5
#Convertir a decimal
print('decimal {:.2f}\n'.format(num))
#Convertir a binario
print('Es Binario {:b}\n'.format(num))
#Octal
print('Es octal: {:o}\n'.format(num))
#Hexadecimal
print('Es Hexadecimal: {:x}\n'.format(num))

#Índices con nombre
indice= '{lenguaje} es un lenguaje de programacion de {tipo_nivel}'
#imprimir el resultado
print(indice.format(lenguaje= 'Python', tipo_nivel='alto nivel'))