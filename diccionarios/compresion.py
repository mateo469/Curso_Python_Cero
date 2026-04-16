import os
os.system('cls' if os.name == 'nt' else 'clear')
"""
La compresión de diccionarios se refiere a técnicas para reducir el espacio que ocupa un diccionario 
(estructura de datos clave-valor) en memoria o en almacenamiento. Esto es útil 
cuando trabajamos con grandes volúmenes de datos o cuando necesitamos transmitir información 
de manera más eficiente.
Una dict comprehension permite construir diccionarios en una sola línea, usando una sintaxis compacta:

{clave: valor for elemento in iterable}

"""
#Ejemplo basico de compresion de diccionario
diccionario = {x: x**2 for x in range(5)}
print(diccionario)

