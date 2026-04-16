import os
os.system('cls')
#Aprenderemos acerca todo lo relacionado con el bucle for, incluyendo el break, continue¨¨
#El bucle for sirve para repetir una accion varias veces, recorriendo una secuencia de datos (Listas,rangos,textos,etc.)
#Ejemplo basico iterar en un rango de numero usando un for
for s in range(1,15,3):
    print(s)

#ejemplo basico.
contador = 0
for i in range(10):
    print('Numero ', contador)
    contador +=1

#Recorrer una lista con un for
nombres = ['Maria', 'Yamileth', 'Salome', 'Karely']
#Agregar el for para imprimir la lista
for lista in nombres:
    print(lista)
    print('+++++++++++++++++++++++++++++++++++++++++++++++')

##Ejemplo 3 usando el input
limite = int(input('Ingrese el numero: \n'))
for x in range(limite): 
    print(x                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      +1)

#Imprimir los numeros de 2 en 2 hasta llegar a 20
"""for p in range(2,20,2):
    print(p)"""

#Imprimir los numeros del 10 al 1.
for p in range(10, 0, -1):
    print('Numeros', p)
    
#for recorrer una cadena de caracteres
nombre = 'Yamileth Rosado'
for e in nombre:
    print(e)
    
#Ejemplo usando el tiempo
import time
for n in range(10, -1, -1):
    print(n)
    time.sleep(1)
        
#Enumerate()
lista3 = [20,80,True, 70.9, 'Sol', 'Salome']
for indice, valor in enumerate(lista3):
    print(f'indice {indice}: Valor {valor}')
    print('---------------------------')

#Bucle for anidado
print('---------------------BUCLE FOR ANIDADO------------------------')
lista1 = ['A','B','C','D']
lista2 = [10, 20, 40, 70]
for x in lista1:
    for y in lista2:
        print(f'{x} x {y}')
        print('----------------')

#Bucle for break. l bucle break en Python se usa para salir anticipadamente de un bucle (for o while) 
# cuando se cumple una determinada condición.
#Ejemplo1
for i in range(10):
    if i == 5:
        break#corta la ejecucion del bucle y termina el proceso de ejecucion
    print(i)

#Ejemplo 2
for numero in range(10):
    if numero == 5:
        print("¡Se encontró el 5! Se detiene el bucle, y no llego a su destino")
        break
    print(f"Número: {numero}")

#Ejemplo 3 bucle break en una lista
lista = ['Maria', 'Pedro', 'Salome', 'Tatiana', 'Yamileth']
buscado = 'Pedro'
for nombre in lista:
    if nombre == buscado:
        print(f'nombre buscado encontrado {buscado}')
        break
    else:
        print(f'{buscado} No se encuentra en la lista')

#bucle for continue: continue sirve para saltar a la siguiente iteración del bucle, ignorando el
# resto del código en esa vuelta.
#Ejemplo1.
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

#Ejemplo 2
telefono = '917-137-83-70'
for t in telefono:
    if t == '-':
        continue
    print(t, end='')
print('\n')

#Bucle for usando break
print('---------------------BUCLE FOR USANDO BREAK Y CONTINUE---------------')
for cont in range(10):
    if cont == 3:#Salta y pasa al siguiente numero
        continue
    elif cont == 5:#Corta el
        break
    print(f'Recta final {cont}')