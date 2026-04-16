import os
os.system('cls' if os.name == 'nt' else 'clear')
#Operador Walrus desde cero
'''
El operador walrus (:=) fue introducido en Python 3.8 y permite asignar y evaluar una variable dentro 
 de una misma expresión. Es útil para escribir código más conciso, especialmente en bucles y condicionales.
 
 ¿Por qué usar el operador walrus?
La principal ventaja del operador walrus es que simplifica ciertos patrones de código comunes, haciendo 
que el código sea más compacto y, en muchos casos, más legible al reducir la redundancia.

Casos de uso comunes
Bucles while
Un caso de uso muy frecuente es en bucles while donde se necesita obtener un valor y comprobar si ese valor
cumple una condición para continuar el bucle.
 Diferencia clave
- Asignación normal (=): asigna, pero no devuelve valor.
- Walrus (:=): asigna y devuelve el valor asignado.

'''
#Ejemplo basico
#Ejemplo simple de un hola mundo
print(n :='Hola Mundo')
comida = []
while(entrada := input('Ingrese la comida deseada ')) !='salir':
    comida.append(entrada)
print(entrada)

#Ejemplo simple sin walrus
texto = input("Escribe algo: ")
if len(texto) > 5:
    print(f"Tu texto tiene {len(texto)} caracteres")

#Usando walrus
if(n := len(texto))> 5:
    print(f'Use Walrus tu texto tiene {n} caracteres')

#Ejemplo de numeros par
if(num := int(input('Ingrese un numero '))) % 2==0:
    print(f'El numero es: {num}')

#Ejemplo con una lista de numeros 
lista = [1,2,3,4,5,6]
if(pares := [n for n in lista if n % 2==0]):
     print(f"Lista de pares: {pares}")

#Walrus con diccionario
usuario = {"nombre": "Mateo", "edad": 24}
if (edad := usuario.get("edad")):#Imprime el resultado buscado
    print("Edad encontrada:", edad)

#Evitar llamadas repetidas a .get() en validacione
producto = {"nombre": "Laptop", "precio": 15000}
if(precio := producto.get("precio")) and precio > 1000:
    print('Producto Premiun:',precio)