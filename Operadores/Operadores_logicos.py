import os
os.system('cls' if os.name== 'nt' else 'clea')
#Operadores logicos
"""
En Python, los operadores lógicos básicos son and, or y not. Se utilizan para combinar 
condiciones booleanas y tomar decisiones en programas. Son esenciales para estructuras como if, while y validaciones.
"""
#Ejemplo bsico simple
x = 10
y = 15
#Aplicar los operadores boleanos
mayor = x > y
print(f'Mayor {mayor}')
menor = x < y
print(f'Menor {menor}')
mayor_que = x >= y
print(f'Mayor que {mayor_que}')
menor_que = x <= y
print(f'Menor que {menor_que}')
igual = x==y
print(f'Igual que {igual}\n')

#Ejercicio practico
edad = 13
tiene_licencia = True
if edad >=18 and tiene_licencia:
    print('Puede conducir\n')
else:
    print('No puedes conducir\n')

    #Intermedio

#Ejemplo simple usando or de verificar los dia de la semana
while True:
    dia = input('Ingrese el nombre del dia ')
    dia.lower
    if dia.isalpha(): #Solo se permiten letras
        break
    else:
        print('Error: No se permiten numeros o simbolos')
#Verificar si el dia ingresado es un fin de semana
if dia== 'sabado' or dia== 'domingo':
    print('Es fin de la semana')
else:
    print('No es fin de la semana')

#Ejemplo de validacion de usuarios
user = input('Ingrese el nombre de usuario: \n')
password = input('Ingrese su contrasena\n')
#Validar el inicio de sesion
if user =='admin' and password== '1234':
    print('Acceso permitido')
else:
    print('Acceso no permitido')

#Ejemplo verificar multiples condiciones
nota = 76
asistencia = 90
if nota >= 80 and asistencia >= 90:
  print('Aprobado')
elif nota >= 70 or asistencia >=90:
    print('Recuperacion')
else:
    print('Reprobado')

#Ejmeplo de acceso premium
edad = 25
pais = 'mexico'
miembro = False
if (edad >= 18 and pais == 'mexico') or miembro:
    print('Acceso Premium')
else:
    print('No tienes acceso premium')