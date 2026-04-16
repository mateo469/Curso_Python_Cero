#Aprenderemos todo acerca el manejo de cadenas en python.
import os
os.system('cls')
cadena = 'HEllo world'
#Acceder a elementos por numero de posicion
print(cadena[2:7])

#Tamaño de la cadena
longitud = len(cadena)
print(f'Tamaño de la cadena: {longitud}')

#Mayuscula e minuscula, capitalize
mayuscula = cadena.upper()
print(f'Mayuscula: {mayuscula}')

#Capitaliza convierte la primera letra en mayuscula
may = cadena.capitalize()
print(f'Capitalize {may}')

#Verificar si la cadena es de tipo es de tipo numerico
digito = cadena.isdigit()
print(f'es digito {digito}')#Devuelve true si es de tipo numerico

alfabetico = cadena.isalpha() #Devuelve verdadero si es alfabetico es decir no contiene digitos o signos
print(f'Alfabeto {alfabetico}')

numerico = '87666'
esNumerico = numerico.isnumeric()
print(f'Es Numerico: {esNumerico}')

contar_letra = cadena.count('o')#cuenta cuantas letras hay repetidadas en la cadena
print(f'Cantidad de o encontrada: {contar_letra}')

texto = 'Hola Mundo'
palabra_reemplazada = texto.replace('Mundo','Java')
print(f'Palabra Reemplazada: {palabra_reemplazada}')

language = 'Python'
inicia = language.startswith('Py')#Devuelve true si inicia con la palabra indicada
print(f'Inicia con : Py {inicia}')
print('ho' in language)

web = "http://www.wikipedia.com"
slice = slice(11,-4) 
sitio = web[slice]
print(sitio)
