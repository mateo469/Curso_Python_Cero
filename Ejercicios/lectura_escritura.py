#Ejercicio de leer el contenido de un archivo de excel en python
import os
import pandas as pd
os.system('cls' if os.name== 'nt' else 'clear')
os.chdir(r'C:\\Users\\monti\\OneDrive\\Documentos\\Python_Cero')

ruta_archivo = "informe.xlsx"
ruta= 'manejo Archivos/archivo.txt'
sobreescritura = 'manejo Archivos/nuevo.txt'
#Proceder a leer el archivo
df = pd.read_excel(ruta_archivo, engine='openpyxl')
print(df.head(2))

#Leer un archivo de texto
try:
    with open(ruta, encoding='utf-8') as file:
        leer = file.read()
        file.close()
except FileNotFoundError as e:
    print('el archivo no existe')
else:
    print(leer)
    
#Sobreescribit un archivo
if os.path.exists(sobreescritura):
    with open(sobreescritura, 'w') as escribir:
        escribir.write('Hola si fui encontrado')
else:
    print('El archivo no fue encontrado')

#Escribir sin borrar contenido
if os.path.exists(sobreescritura):
    with open(sobreescritura, 'a') as reinscrito:
        reinscrito.write('\nContinuo escribiendo informacion')
else:
    print('El archivo no fue encontrado')
