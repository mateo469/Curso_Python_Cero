#Aprenderemos acerca de las palabras reservadas en python
#las palabras reservadas son palabras que no pueden usarse para definir nombres de variables

#Ejemplos de palabras reservadas
#Mostrar todas las palabras reservadas
import os
os.system('cls')

#Importar la libreria keyword
import keyword

#Crear una variable que guarde la lista de palabras reservadas
reservada = keyword.kwlist
print(f'Lista de palabras reservadas: \n {reservada}')

#Forma 2 de imprimir la lista de palabras reservadas usando un for
for i in keyword.kwlist:
    print(i)
    print('-----------------------------------------')