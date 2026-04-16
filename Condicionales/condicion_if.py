#Ejemplo basico del condicional if, ejecula la condicion if si la condicion se cumple de lo contrario
#si la codicion es falsa la condicion if se ignora al momento de ejecutar.
import os
os.system('cls')

#Ejemplo Basico
edad = 19
#Crear crear la condicion si la edad es mayor a 18 Años.
if edad > 18:
    ##Escribir el mensaje de impresion.
    print('Eres mayor de ', edad)

    
#   Ejemplo 
edad = 19
if edad >18 and edad <25:
    print('Se encuentra en el rango entre 18 a 25')
else:
    print('No se encuentra en el rango entre 18 a 25')

#Ejemplo
my_var = 'Hola Mundo'
if not my_var:
    print('La variable esta vacia')
else:
    print('La variable no esta vacia')