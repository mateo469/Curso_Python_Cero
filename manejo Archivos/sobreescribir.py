import os
os.system('cls' if os.name== 'nt' else 'clear')
#Sobreescribir archivos en python desde cero.abs

#Ejemplo basico de un archivo que existe
ruta = 'manejo Archivos/archivo.txt'
#Realizar la operacion
with open(ruta, 'w',encoding='utf-8') as file:
      file.write("\nEste texto reemplaza todo lo anterior.\n")
      file.write("Cada vez que ejecutes, se sobrescribe.")


#Verificar si un archivo existe
if os.path.exists(ruta):
      print('El archivo existe')
else:
      print('El archivo no existe en la ruta')

#Ejemplo sobreescritura de archivo solo si el archivo existe
if os.path.exists(ruta):
      with open(ruta,'w') as f:
            f.write("\nEste texto reemplaza todo lo anterior.\n")
            f.write("Cada vez que ejecutes, se sobrescribe.\n")
            f.write('Hola Mundo python')
else:
      print('El archivo no existe')

#ejemplo si no existe el archivo crearlo
ubicacion = 'manejo Archivos/archivo2.txt'
with open(ubicacion,'w') as file2:
      file2.write('Primer registro de informacion')

#Añade contenido al final sin borrar lo existente.
with open(ruta,'a') as final:
      final.write('\nVoy al final de la informacion sin borrar a los demas')
      final.write('Ya entendi no te elimine, segui escribiendo en el mismo archivo')

#Crear un archivo
ruta_archivo = 'manejo Archivos/nuevo_archivo.txt'
with open(ruta_archivo,'x', encoding='utf-8') as n:
      n.write('El archivo acaba de ser creado')
