#Crear una calculadora desde cero con las funciones basicas, suma, resta, multiplicacion,divicion
import os
os.system('cls')

#Agregar la restrinccion que solo me permita numeros
def pedirNumero(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: solo se permiten números. Intenta de nuevo.")
        
#Crear las funciones de la calculadora
def sumar(a, b):
    return a + b
#Resta
def restar(a, b):
    return a - b
#Multiplicar
def multiplicar(a,b):
    return a * b
#Dividir
def dividir(a,b):
    if b ==0:
        return "Error: No se puede dividir entre cero"
    else:
      return a / b

#Realizar la operacion
while True:
    print("\n=== CALCULADORA CON MENÚ ===")
    print("1) Sumar")
    print("2) Restar")
    print("3) Multiplicar")
    print("4) Dividir")
    print("5) Salir")

    opcion = input("Elige una opción: ")

    if opcion == "5":
        print('Saliendo de la operacion...')
        break

    if opcion not in ("1","2","3","4"):
        print("Opción inválida")
        continue

    a= pedirNumero("Ingresa el primer número: ")
    b = pedirNumero("Ingresa el segundo número: ")

    if opcion == "1":
        print("Resultado:", sumar(a, b))
    elif opcion == "2":
        print("Resultado:", restar(a, b))
    elif opcion == "3":
        print("Resultado:", multiplicar(a, b))
    elif opcion == "4":
        print("Resultado:", dividir(a, b))