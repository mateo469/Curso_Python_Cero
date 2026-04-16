import os
os.system('cls')
#Aprenderemos a unir conjuntos
#Crear conjunto
#Los conjunto no permiten datos duplicados
A = {1,2,3,4,2,5,7}
B ={4,7,8,9,10,12}
#Ver el tipo de datos
print(f'Tipo Dato {type(A)}')

#Agregar un nuevo elemento
B.add(15)
print(B)

#Eliminar un elemento al azar
A.pop()
print(A)

#Union de conjunto
union = A | B
print('Union ', union)

#Interseccion.
Interseccion = A & B
print('Interseccion: ', Interseccion)#Muestra solo los datos que se repiten en ambas

diferencias = A - B
print(f'Diferencias: {diferencias}')   # Diferencia: #Muestra los valores que no se repiten en la segunda conjunto
difSimetrica = A ^ B
print(f'Diferencia simetrica: {difSimetrica}')# Diferencia simétrica: #Muestra todos los datos de ambas ignorando los repetidos

#Modificar 
A.update(B)
print(f'Modificado {A}')
A.difference(B)
print(f'Diferents {A}')

#Crear una lista de numeros y convertirla a un set
numeros = [1,2,3,4,5,7,8,9,2,5,3,7]
print(f'Lista de numeros {numeros}')

#Convertir la lista creada a un set
conjuntos_numero = set(numeros)
print(type(conjuntos_numero))