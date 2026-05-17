import os
os.system('cls')
"""
Para leer archivos en Python desde cero, lo esencial es entender cómo abrirlos con open(), 
elegir el modo correcto (r, w, a, etc.), y luego procesar su contenido línea por línea o completo. 
Usar with open(...) es la forma más segura porque cierra el archivo automáticamente."""

os.chdir(r'C:\\Users\\monti\\OneDrive\\Documentos\\Python_Cero')
#Importar la libreria para archivos csv
import csv
#Abrir y leer archivos en python 
#Ejemplo basico de lectura de archivos

try:
    with open('manejo Archivos/archivo.txt','r',encoding='utf-8') as file:
        leer = file.read()
except FileNotFoundError:
    print('El archivo no ha sido encontrado')
else:
    print(leer)

#Leer archivo line por linea usando un for
ruta = 'manejo Archivos/archivo.txt'
with open(ruta,'r',encoding='utf-8') as file2:
    for linea in file2:
        print(linea.strip())
print('----------------------------------------\n')


#Leer archivo en forma de lista
with open(ruta,'r',encoding='utf-8') as file3:
    lineas = file3.readlines()
    print(f'Usando readlines: {lineas}')

#Lectura de archivos CSV    
"""import csv
with open('Document.csv', newline='', encoding='utf-8') as archivo:
    lector = csv.reader(archivo)
    for fila in lector:
        print(fila)
        """
        
#Leer archivos JSON
"""import json

with open('archivo.json', 'r', encoding='utf-8') as archivo:
    datos = json.load(archivo)
    print(datos)"""

#Manejos de excepciones en lecturas de archivos
try:
    with open('manejo Archivos/archivo.txt') as archivo:
        leer = archivo.read()
        archivo.close()
        print(leer)
except FileNotFoundError:
    print('El directorio del archivo no a sido encontrado')
else:
    print('\nSe encontro el archivo')

