import os
os.system('cls' if os.name =='nt' else 'clear')
#OPERADORES TERNARIos
'''
En Python, el operador ternario, también conocido como expresión condicional, es una forma concisa 
de escribir una instrucción if-else en una sola línea. Su estructura es: valor_si_verdadero if condicion 
else valor_si_falso. Permite asignar un valor u ejecutar una acción basándose en una condición. 

Concepto básico
Definición: Un operador ternario evalúa una condición y devuelve un valor según sea verdadera o falsa.

Sintaxis estándar:
resultado = valor_si_verdadero if condición else valor_si_falso
'''

#Ejemplo Basico
edad = 19
mayor_edad = 'Mayor de edad' if edad >=18 else 'Menor de edad'
print(mayor_edad)

#Ejemplo 2 de verificar si un munero es par
num = 7
par = 'par' if num % 2== 0 else 'Impar'
print(f'EL Numero {num} es {par}\n')

#Numeros par usando funciones
# Ejemplo 3: Función con retorno ternario
def es_par(n):
    return "Par" if n % 2 == 0 else "Impar"
print(es_par(7))  # Impar

#Ejemplo del operador ternario usando una lista
numeros = [1, 2, 3, 4]
pares = ['par' if n % 2== 0 else 'Impar' for n in numeros]
print(f'\nNumeros Pares: {pares}')

#Ejemplo de numero positivo vs negativo
numero = -3
resultado = 'Positivo' if numero > 0 else 'Negativo'
print(f'Numero positivo vs negativo: {resultado}\n  ')

#Ejemplo Intermedio de verificar la edad por el rango de persona
edades= 98
categoria = 'niño' if edades < 12 else 'Adultos' if edades < 65 else 'Adulto mayor'
print(f'Categoria: {categoria} \n')

#Ejemplo de forma alternativa poco usadas
es_bonito= False
apriencia = ('feo','Bonito')[es_bonito]
print(f'apariencia: {apriencia}\n')

#Ejemplo de operador ternario para evaluar la calificacion del alumno
nota = float(input('Ingrese su Calificacion final: \n'))
calificacion = 'Excelente' if nota >= 90 else 'bueno' if nota >=70 else 'Reprobado'
print(f'Imprimir la nota de la calificacion: {nota} Mensaje: {calificacion}\n')

#Ejemplo Avanzados
# Ejemplo 6: Diccionario con ternario
usuario_Activo = True
perfil = {'estado':'Activo' if usuario_Activo else 'Inactivo'}
print(f'perfil: {perfil} \n')

#Ejemplos de numeros positivos y negativos usando funciones lambda
evaluar = lambda x: 'Positivo' if x > 0 else 'Cero' if x == 0 else 'Negativo'
print(f'{evaluar(-2)}\n')

#Múltiples condiciones combinados con operadores logicos
edad = 12
ticket= True
acceso = 'Acceso permitido' if edad >=18 and ticket else 'Acceso denegado'
print(f'Motrar resultado: {acceso}')

#Compresion de lista
lista = [1,2,3,4,5]
resultado = ['Par' if n % 2 ==0 else 'Impar' for n in lista]
print(f'Resulado : {resultado}')