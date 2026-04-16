##Juego papel y tijera aplicando lo aprendido
import os
import random

opciones = ['papel','tijera','piedra']
def determinar_jugador(usuario,computadora):
    if usuario == computadora:
        return 'Empate'
    elif ((usuario == 'papel' and computadora == 'tijera')or\
    (usuario == 'tijera' and computadora == 'piedra')or\
        (usuario == 'piedra' and computadora == 'papel')):
        return 'Ganaste'
    else: 
        return 'Perdiste'

#Crear la funcion para jugar
def jugar():
    print('Bienvenidos al juego de piedra, papel, tijera')
    while True:
        usuario = input("Elige piedra, papel o tijera (o 'salir'): ").lower()
        
        #Realizar la validacion del usuario
        if usuario == 'salir':
            print('Gracias por jugar')
            break
        if usuario not in opciones:
            print('Opcion invalida intente de nuevo')
            continue
        computadora = random.choice(opciones)
        print(f'La computadora eligio: {computadora}')

        resultado = determinar_jugador(usuario, computadora)
        print(resultado)
        print("-" * 30)
jugar()