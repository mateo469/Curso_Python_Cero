import os
os.system('cls' if os.name== 'nt' else 'clear')
"""
Para eliminar archivos en Python, se utilizan funciones del módulo estándar os. 
La más común es os.remove(), que borra un archivo específico.
"""
import shutil
#Eliminar carpeta con contenido o vacia
#Eliminar un archivo y verificar si existe antes
ruta = 'carpeta'

try: 
    os.remove(ruta)#Eliminar archivos
    os.rmdir(ruta)#Elimina carpeta vacia
    shutil.rmtree(ruta)#Elimna carpta con informacion
except FileNotFoundError:
    print('El archivo no existe')
except PermissionError:
    print(ruta + ' No tienes permiso para eliminar la carpeta')
except OSError:
    print('No puede elimnar usando esta funcion')
else:
    print('Eliminacion correcta')

#Eliminar un archivo
ruta_origen = 'manejo Archivos/nuevo_archivo.txt'
os.remove(ruta_origen)

#Verificar antes de eliminar
archivo = "ejemplo.txt"

if os.path.exists(archivo):
    os.remove(archivo)
    print("Archivo eliminado.")
else:
    print("El archivo no existe.")

#Eliminar carpetas vacias
os.rmdir("mi_carpeta")
