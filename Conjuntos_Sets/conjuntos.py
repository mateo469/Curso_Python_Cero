"""los conjuntos (o sets) son colecciones desordenadas de elementos únicos. Se utilizan para
almacenar múltiples elementos en una sola variable y son útiles cuando necesitas evitar 
duplicados o realizar operaciones de teoría de conjuntos (como uniones, intersecciones, 
diferencias, etc.)."""
import os
os.system('cls')

#Aprederemos acerca de los conjuntos en python desde cero
#Ejemplo basico de conjuntos
primerConjunto= {1,2,3,4,5,2}#No permiten duplicados
print(primerConjunto)

#verificar que tipo es 
print(type(primerConjunto))

#Ejemplo de conjunto vacio
conjunto_vacio = set()
print(f'Conjunto vacio: {conjunto_vacio}')

#Ejemplo de conjuntod de string
letras = set(["a", "b", "c"])
print(f'Conjunto de cadenas: {letras}')

#Ejemplo 2 de conjuntos con diferentes tipos de datos
conjunto = {'Maria', 'Salome', True, 24, 1.55, 'Yamileth', 'Elizabeth Marquez','Ana' }
#Acceder a un elemento del conjunto
lista = list(conjunto)#Convertir el conjunto en una lista
print(lista[2])
#Verificar si un elemento existe en el conjunto
if 'Salome' in conjunto:
    print('El elemento existe')
else:
    print('No existe')
    
#Agregar un nuevo elemento al conjunto
conjunto.add('Mish')
print(conjunto)

#Eliminar un elemento del conjunto
conjunto.remove('Ana')
print(f'tupla actualizada de eliminacion: {conjunto}')
#Eliminar un elemento al azar
conjunto.pop()
print(f'elemento eliminado al azar: {conjunto}')

#Eliminar datos cuando no estas seguro
conjunto.discard('sol')
print('eliminar datos ', conjunto )

#eliminar todo el conjunto
#conjunto.clear()
#print(conjunto)

#Crear un for para acceder a todos los elmentos del conjunto.
for elemento in conjunto:
    print(f'Bucle. {elemento}')
    print('------------------------------------------')

#union de conjuntos
#Ejemplo 3 de union de conjuntos
A = {1, 2, 3, 4, 5, 6, 7}
B = {6, 7, 8, 11, 9, 2}
union = A | B
print(F'Union de conjunto: {union}')   # Unión:   
interseccion = A & B
print(f'Interseccion {interseccion} ')                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                # Intersección: 
diferencias = A - B
print(f'Diferencias: {diferencias}')   # Diferencia: 
difSimetrica = A ^ B
print(f'Diferencia simetrica: {difSimetrica}')   # Diferencia simétrica: 

#Modificar 
A.update(B)
print(f'Modificado {A}')
A.difference(B)
print(f'Diferentes {A}')

