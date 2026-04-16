import os
os.system('cls')

#               MATCH DESDE CERO EN PYTHON
"""
El match-case en Python es una característica introducida en la versión 3.10 que permite realizar 
pattern matching (coincidencia de patrones), funcionando como una alternativa más potente 
y expresiva al clásico if-elif-else o al switch-case de otros lenguajes.

¿Para qué sirve?
La sentencia match se utiliza para:
Simplificar el código condicional: Permite escribir código más claro y conciso, especialmente cuando se 
manejan múltiples casos o patrones complejos.
Mejorar la legibilidad: La sintaxis clara y expresiva de match hace que el código sea más fácil de 
entender y mantener.
Aumentar la seguridad: La coincidencia de patrones permite detectar errores de manera más efectiva y 
evitar excepciones inesperadas.
¿Cómo funciona?

La sintaxis básica de la sentencia match
match valor:
  case patrón1:
    # Código a ejecutar si el valor coincide con el patrón1
  case patrón2:
    # Código a ejecutar si el valor coincide con el patrón2
  ...
  case patrónN:
    # Código a ejecutar si el valor coincide con el patrónN

Ventajas frente a if-elif-else
Aspecto	if-elif-else	match-case
Legibilidad	Se vuelve largo y repetitivo	Más claro y estructurado
Flexibilidad	Comparación simple	Permite patrones complejos (listas, tuplas, clases)
Mantenimiento	Difícil con muchos casos	Fácil de extender y mantener
"""
#Ejemplo basico
#Ingresar dias de la semana
dia= input('Ingrese el dias de la semana: ')
dia = dia.capitalize()
if not dia.isalpha():
    print('Por favor, ingrese solo letras (nada de números o caracteres especiales).')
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
        case 'Sabado':
            print(f'El dia de la semana es {dia}')
        case 'Domingo':
            print(f'El dia de la semana es {dia}')
        case _:
            print(f'El dia {dia} de la semana no existe')

#Evaluar numeros
def evaluar(numero):
    numero = input('Ingrese el numero: ')
    if not numero.isnumeric():
        print('Por favor ingrese numero, no se permiten texto')
    else:
      match numero:
         case 1:
             print("Uno")
         case 2:
             print("Dos")
         case _:
             print("Otro número")
evaluar(2)

#Ejemplo de calificaciones de los alumnos de x materias
nombre = input('Ingrese su nombre: ').casefold()
nombre= nombre.upper()
if not nombre.isalpha():
    print('No se permiten numeros, tiene que ser de tipo cadena')
else:
    try:
        calificacion = int(input('Ingrese su calificacion: '))
        if not 0 <= calificacion <= 100:
            print('Por favor ingrese un número entre el 0 y 100')
        else:
            match calificacion:
                case 100:
                    print(f"Felicidades {nombre}, eres un excelente alumno 🏆")
                case cal if 80 <= cal < 100:
                    print(f"Excelente trabajo, {nombre} 💪")
                case cal if 70 <= cal < 80:
                    print(f"{nombre}, tu rendimiento es regular. ¡Puedes mejorar! ⚠️")
                case _:
                    print(f"{nombre}, estás reprobado. ¡No te rindas! 💡")
            print(f'{nombre} {calificacion}')
    except ValueError:
        print('Por favor ingrese números enteros')

#Manejo del estado de un codigo
def analizar_estado(codigo):
    
    match codigo:
        case 200:
            return "OK"
        case 404:
            return "No encontrado"
        case 500:
            return "Error interno"
        case _:
            return "Código desconocido"
print(analizar_estado(500))

#Patrones con estructuras
punto = (0, 5)
match punto:
    case (0, 0):
        print("Origen")
    case (0, y):
        print(f"Está sobre el eje Y en {y}")
    case (x, 0):
        print(f"Está sobre el eje X en {x}")
    case (x, y):
        print(f"Coordenadas: {x}, {y}")
    case _:
        print('No se encuentra el eje')

#Multiples valores
match dia:
    case "sábado" | "domingo":
        print("Fin de semana")
    case _:
        print("Entre semana")
    