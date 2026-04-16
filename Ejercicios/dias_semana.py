#Este ejercicio tiene la finalidad de que el usuario podra ingresar los dias de la semana
import os
os.system('cls' if os.name== 'nt' else 'clear')

#Crear una funcion que tedra la informacion
dia = input('Ingrese el dia de la semana:\n ').capitalize()
def semana(dia):

    #Crear una validacion que solo se permitan tipo str
    if not dia.isalpha():
        print('No se permiten datos de tipo numerico, solo texto')
    else:
        match dia:
            case 'Lunes':
                print(f'El dia de la semana es {dia}')
            case 'Martes':
                print(f'El dia de la semana es {dia}')
            case 'Miercoles':
                print(f'El dia de la semana es {dia}')
            case 'Jueves':
                print(f'El dia de la semana es {dia}')
            case 'Viernes':
                print(f'El dia de la semana es {dia}')
            case 'Sabado' | 'Domingo':
                print(f'{dia} es fin de semana')
            case _:
                print(f'{dia} el nombre no existe en la semana')
semana(dia)