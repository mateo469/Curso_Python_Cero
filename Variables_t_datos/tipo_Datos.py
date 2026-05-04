import os
os.system('cls')
#Aprenderemos sobres los tipos de datos que maneja python y los mas usados
def datos():
    entero = 2
    print(f'\nDatos entero {entero}')
    decimal = 4.5
    print(f'\nNumero decimal {decimal}')
    complejo = 46
    cadena = 'Hello world'
    print(f'\nCadena de texto: {cadena} ')
    booleano = True                                                                                                                 
    print(f'\nDatos booleanos: {booleano}')
    Lista = [44,'Hola',4.5,True, (2,3,'gggd'),{'Nombre':'Fernanda'}]
    print(f'Dato de tipo lista: {Lista}')

    diccionario = {'Nombre':'Salome'} 
    print(f'Diccionario: {diccionario}')

    tuplas = (21,'hola',[1,2,3,4,5],{'Nombre':'Jessica'})
    print(f'Tuplas {tuplas}')

    sets = {1,2,3,4,'hello'}
    print(f'Sets, o conjnto {sets}')

    x = frozenset({"apple", "banana", "cherry"})
    print(type(x))
    #Type date bytes
    byt = bytes(5)
    print(f'Tipo de datos tipo bytes: {type(byt)}')

if __name__ == '__main__':
    datos()