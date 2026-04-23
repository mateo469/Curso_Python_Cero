import os
os.system('cls')
import re

"""
Las expresiones regulares en Python son una herramienta poderosa para buscar, validar y manipular 
texto. Se trabajan con el módulo re, que permite definir patrones y aplicarlos a cadenas de caracteres.
Aprender desde cero implica entender la sintaxis básica, las funciones 
principales y practicar con ejemplos simples.

¿Para qué sirven?
Las expresiones regulares tienen múltiples aplicaciones, incluyendo:
Búsqueda de texto:
Permiten encontrar todas las instancias de un patrón específico en un texto. 
Validación de datos:
Se utilizan para verificar si una cadena de texto cumple con un formato específico, como direcciones de correo 
electrónico o números de teléfono. 
Extracción de información:
Ayudan a extraer datos específicos de un texto basándose en patrones definidos. 
Reemplazo de texto:
Permiten reemplazar partes de una cadena de texto que coincidan con un patrón por otras cadenas. 
Ejemplos de metacaracteres:
.: Coincide con cualquier carácter.
*: Coincide con cero o más ocurrencias del carácter anterior.
+: Coincide con una o más ocurrencias del carácter anterior.
?: Coincide con cero o una ocurrencia del carácter anterior.
[]: Define un conjunto de caracteres.
(): Define un grupo de caracteres.
^: Coincide con el inicio de una cadena.
$: Coincide con el final de una cadena.

🧩 Principales símbolos en regex
Símbolo	Significado	Ejemplo
.	Cualquier carácter excepto salto	a.c → "abc"
\d	Dígito (0-9)	\d{2} → "23"
\w	Carácter alfanumérico o guion bajo	\w+ → "abc123"
\s	Espacio en blanco	\s
^	Inicio de línea	^Hola
$	Fin de línea	mundo$
[]	Conjunto de caracteres	[aeiou]
`	`	O lógico
()	Agrupación	(abc)+
?	0 o 1 ocurrencia	colou?r
*	0 o más	a*
+	1 o más	a+ 


Funciones esenciales del módulo re
Función	Uso	Ejemplo
re.search()	Busca la primera coincidencia en una cadena	re.search("abc", "123abc456")
re.match()	Verifica si el inicio de la cadena coincide	re.match("abc", "abcdef")
re.findall()	Devuelve todas las coincidencias	re.findall("\d+", "Edad 23, año 2026")
re.sub()	Reemplaza coincidencias por otro texto	re.sub("\d+", "X", "Edad 23")
re.split()	Divide una cadena según el patrón	re.split("\s+", "Hola mundo Python")

"""

#Expresiones regulares 
#Ejemplo basico search buscar primeras coincidencias
mensaje = 'Hola mundo'
n = re.search("Hola", mensaje)
print(n)
print(f'Texto encontrado {n.group()}\n')

#Ejemplo de encontrar y validar numeros, encontrar las primeras coincidencias
texto= 'Hola mi numeros telefonico son: 917-137-8370 y el segundo numero es: 917-137-9116'
filtrar = r'\d{3}-\d{3}-\d{4}+'
resultado = re.search(filtrar,texto)
if resultado:
    print(f'Resultados: texto encontrado {resultado.group()}, numero de posicion {resultado.start()}\n')
else: 
    print('No se ha encontrado\n')

#Ejemplo re.findall() devolver todas las coincidencias
tex1 = "Tengo 2 perros y 3 gatos"
numeros = re.findall(r'\d',tex1)
print(numeros)

#Extraer numeros del texto
texto = "abc123xyz45"
dat = re.findall(r"\d+", texto)
print(f'Numeros encontrados {dat}')

#Ejemplo 2 de la expresion regular findall
animal = '2 perros, 3 gatos, 4 vacas'
num = re.findall(r'\d',animal)
print(f'\n coincidencia {num}\n')

#Reemplazar textos
texto = 'Hola me puede dar tu numero: 917-137-8370'
reemplaza = re.sub(r'\d','X',texto)
print(reemplaza)

# Extraer correos
texto = "Contacto: prueba@email.com"
emails = re.findall(r"\w+@\w+\.\w+", texto)
print(emails)

#Validacion de numeros telefonicos
telefono = '9171378937'
if re.fullmatch(r'\d{10}', telefono):
    print('Telefono valido')
else:
    print('Numero invalido')

# Validar un número de teléfono (ejemplo: +52-123-456-7890)
patron = r"^\+\d{2}-\d{3}-\d{3}-\d{4}$"
print(bool(re.match(patron, "+52-123-456-7890")))  # True

#Agrupaciones
texto = "Fecha: 07-04-2026"
resultado = re.search(r"(\d{2})-(\d{2})-(\d{4})", texto)
print(resultado.group(1))  # día
print(resultado.group(2))  # mes
print(resultado.group(3))  # año

# Validar un correo electrónico
patron = r"^[\w\.-]+@[\w\.-]+\.\w+$"
print(bool(re.match(patron, "usuario@mail.com")))  # True

#Extraer palabras que empiezan con mayusculas
parrafo = "Pedro y Maria fueron al cine"
print(re.findall(r"\b[A-Z][a-z]+",parrafo))

# Reemplazar múltiples espacios por uno solo
texto = "Hola    mundo   en   Python"
print(re.sub(r"\s+", " ", texto))  # "Hola mundo en Python"

#Obtener los numeros de un texto
text = "abc123xyz45"
dat_encontrado= re.findall(r'\d+', text)
print(f'\nNumeros encontrados: {dat_encontrado}')