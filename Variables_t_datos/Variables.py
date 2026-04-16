import os
os.system('cls')

#Aprenderemos a declarar variable desde cero
Variable = 'Hello world'
print('Imprimir mi primer variable ',Variable)

#Ejemplo 2 de declarar variables
mi_Variable = [1,2,3,['Sol','Mar'],{23,45,6},{'ciudad':['CDMX','Veracruz','Tabasco']}]
for x, y in enumerate(mi_Variable):
    print(f'{x} : {y}')
