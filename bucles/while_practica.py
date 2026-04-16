import os
os.system('cls')

#Ejemplo basico practico, ahorrar dinero
objetivo = float(input('Ingrese la cantidad de dineros que quieres ahorrar: '))
ahorro = 0
while ahorro < objetivo:
    cantidad_dolar = float(input('Cantidad de dolar a ahorrar: \n'))
    ahorro += cantidad_dolar
print('Has llegado a tu meta de ahorro ', ahorro)


"""""
Ejemplo 1: Validar la entrada del usuario 🔒
Este es un caso de uso común. El bucle while se utiliza para asegurarse de que el usuario ingrese un valor 
válido antes de que el programa continúe. El bucle no terminará hasta que la condición se cumpla.
"""
# Pedir un número entre 1 y 10
try:
    numero_ingresado = int(input("Ingresa un número entre 1 y 10: "))
# El bucle se ejecuta mientras el número NO esté en el rango
    while not (1 <= numero_ingresado <= 10):
        
        print("¡Número incorrecto! Por favor, intenta de nuevo.")
        numero_ingresado = int(input("Ingresa un número entre 1 y 10: "))

    print(f"¡Gracias! Has ingresado el número {numero_ingresado}.")

except ValueError as e:
    print('Solo se permiten numeros')                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          
else:
    print('Operacion realizada')
finally:
    print('finalizando operacion')

"""""
Ejemplo 2: Proceso de pago con múltiples opciones 💰
Aquí se usa el bucle while para simular un proceso de pago, permitiendo al usuario ingresar el costo de 
varios artículos hasta que decida terminar. Es un ejemplo de un bucle controlado por una condición 
interna que cambia.
"""
total_compra = 0
continuar_comprando = True # Condición inicial del bucle
while continuar_comprando:
    costo_articulo = input("Ingresa el costo del artículo (o 'fin' para terminar): ")

    if costo_articulo.lower() == 'fin':
        print("¡Proceso de compra terminado!")
        continuar_comprando = False # Cambiamos la condición para salir del bucle
    else:
        try:
            # Intentamos convertir la entrada a un número flotante
            costo_numerico = float(costo_articulo)
            total_compra += costo_numerico
            print(f"Subtotal: {total_compra:.2f}")
        except ValueError:
            # Manejamos el error si la entrada no es un número
            print("Entrada no válida. Por favor, ingresa un número o 'fin'.")

print(f"El total de tu compra es: ${total_compra:.2f}")

#Crear un contador de longitud de cadenas
texto = 'Hola mundo'
contador = 0
while contador < len(texto):
    print(f'Caracteres {texto[contador]}')
    contador +=1
print('Contador letras: ', texto)