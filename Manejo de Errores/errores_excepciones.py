import os
os.system('cls')
"""
En Python, el manejo de errores y excepciones permite que tu programa no se detenga abruptamente 
ante fallos, sino que pueda controlarlos y responder de forma adecuada. Se logra principalmente 
con las sentencias try, except, else y finally.

Tipos de errores en Python
Errores de sintaxis: Ocurren cuando el código está mal escrito (ejemplo: falta de dos puntos en un if).
Estos se detectan antes de ejecutar el programa.

Excepciones: Son errores que ocurren durante la ejecución, como dividir entre cero o intentar abrir 
un archivo inexistente. Estas sí pueden manejarse para evitar que el programa termine inesperadamente.

try: Bloque donde se ejecuta el código que puede fallar.
except: Bloque que captura la excepción y define cómo manejarla.
else: Se ejecuta si no ocurre ningún error.
finally: Se ejecuta siempre, ocurra o no una excepción (ideal para liberar recursos).

Excepciones comunes
ZeroDivisionError: División entre cero.
ValueError: Conversión inválida de tipos (ejemplo: int("abc")).
FileNotFoundError: Archivo inexistente.
IndexError: Índice fuera de rango en listas.
KeyError: Clave inexistente en diccionarios.
"""

#Aprenderemos desde cero a manejar los errores de exepciones en python desde cero.
#Ejemplo basico
import os
os.system('cls')

try:
    num1 = 10
    num2 = 'gd'
    division = num1 / num2
    print(f'Resultado de la divicion es: {division:.2f}')#Generar error, no se puede dividir entre cero
except ZeroDivisionError as e:
    print('Error no se puede dividir entre 0 ')
except TypeError:
    print('Error no se puede dividir en cadena de texto')
else:
    print('La operacion ha sido exitosa')
finally:
    print('Finalizando operacion')

#Ejemplo basico de manejo de excepciones
try:
     num1 = float(input('Ingrese el primer numero:\n'))
     num2 = float(input('Ingrese el segundo numero:\n'))
     resultado = num1 / num2
except ValueError:
    print('Ingrese solo numero')#Se imprime cuando intruducimos textos
except ZeroDivisionError:
    print('No se puede dividir entre cero')
except Exception as e:
    print(e)
    print('Algo salio mal') 
else: # se imprime si no ocurre ningun error                        
    print('La operacion fue exitosa')
#el finally siempre Se ejecuta cuando haya o no excepción.    
finally:
    print('Finalizando Operacion')

#EJEmplo de leer archivos.
try:
    with open('archivo.txt', 'r') as contenido:
       leer = contenido.read()
except FileNotFoundError:
    print('El archivo no existe')
else:
    print('Lectura exitosa')
finally:
    print('Terminando proceso')

    