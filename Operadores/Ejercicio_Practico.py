import os
os.system('cls')
#escribir un programa que permital al usuario ingresar la nota de su calificacion, despues validar
#  si el usuario paso o reprovo la materia
while True:
    nombre = input('Igrese el nombre del alumno ')
    if nombre.isalpha(): #Solo se permiten letras
        break
    else:
        print('Error: No se permiten numeros o simbolos')


#Problema a resolver 2
#Escribir un programa que contenga las notas de 3 examenes y saque el promedio final
materia = input('Ingrese el nombre de la materia: ')
nota1 = float(input('Ingrese su primera Nota: '))
nota2 = float(input('Ingrese su primera Nota: '))
nota3 = float(input('Ingrese su primera Nota: '))

#Obtener el promedio final
promedio_final = (nota1 + nota2 + nota3)/3
#Verificar si el alumno aprobo la materia
if promedio_final == 100:
    print(f'sacaste una calificacion final {promedio_final} excelente alumno')
elif promedio_final >= 80:
    print(f"sacaste una calificacion final {promedio_final} Buen alumno aprovado")
elif promedio_final >=70:
    print(f'sacaste una calificacion final {promedio_final} Aprovado, necesitas aplicarte en {materia}')
else:
    print(f'Lo siento estas reprovado, necesitas aplicarte sacaste {promedio_final}')