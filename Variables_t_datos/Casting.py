#Aprenderemos a convertir los tipos de datos
import os
os.system('cls')

def casting():
    numero = 10
    decimal = 12.4
    booleano = True
    texto = '12'
    #Realizar la convercion de tipo de datos
    #Entero a decimal
    ent_dec = float(numero)
    print(ent_dec)
    print(type(ent_dec))
    #Decimal a entero
    dec_ent = int(decimal)
    print(dec_ent)
    print(type(dec_ent))
    #texto a decimal
    tex_dec = float(texto)
    print(tex_dec)
    print(type(tex_dec))
    cadena = 'gfff'#Si contiene informacion devuelve True
    cad_bool = bool(cadena)
    print(type(cadena))
    print(f'\nCadena a boleano: {cad_bool}')

    tupla = (1,2,3,4,{'Nombre':'Salome'},'Hello World', {'Python','Java',10})
    tup_list = list(tupla)
    print(type(tup_list))
    print(f'\nTupla A lista: {tup_list}')

if __name__ == '__main__':
    casting()
