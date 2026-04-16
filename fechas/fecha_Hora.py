import os
os.system('cls')
#    FECHAS Y HORA DESDE CERO
from datetime import datetime, date, time, timedelta
import datetime
import time
import locale #Libreria para configurar idioma
from dateutil.relativedelta import relativedelta 

"""
El manejo de fechas en Python se realiza principalmente a través del módulo incorporado datetime. 
Permite obtener la fecha actual con datetime.now(), formatear fechas a cadenas con strftime(), convertir 
cadenas a objetos con strptime(), y realizar aritmética de tiempo (sumar/restar días o semanas) usando timedelta

Formatear fechas (Objeto -> Cadena) 
Usa strftime() para convertir objetos de fecha a texto legible. 
freeCodeCamp
freeCodeCamp
 +1
%Y: Año (4 dígitos)
%m: Mes (01-12)
%d: Día (01-31)
%H:%M:%S: Hora, minutos, segundos 

"""
#Fecha y hora actual
fecha_actual = datetime.datetime.now()
print(f'Fecha Y hora actual: {fecha_actual}\n')

#Mostrar solo la fecha
fecha = date.today()

#configurar el idiaoma a español
locale.setlocale(locale.LC_TIME, 'es-MX.UTF-8')

#Crear una funcion para mostras las fechas del tiempo
def tiempo():
    hoy= date.today()#Solo la fecha
    año= fecha_actual.year
    mes = fecha_actual.month
    dia = fecha_actual.day
    hora = fecha_actual.hour
    minuto = fecha_actual.minute
    segundos = fecha_actual.second
    print(f'Año: {año} \nMes: {mes} \nDia: {dia} \nHora: {hora} \nMinuto: {minuto} \nSegundos: {segundos}\nFecha: {hoy}\n')
#llamar a la funcion creada para imprimir la informacion proporcionada
if __name__ == "__main__":
    tiempo()

def nombre_fechas():
    nombre_day = fecha_actual.strftime('%A')
    mes_ing = fecha_actual.strftime('%B')
    print(f'Nombre dia: {nombre_day}\nNombre Mes: {mes_ing}\n')
if __name__ == "__main__":
    nombre_fechas()

#Crear fechas personalizadas
fecha_personalizada = datetime.date(2000, 12, 10)
print(f'Fecha personalizada: {fecha_personalizada}\n')
#Crear hora personalizada
hora_personalizada = datetime.time(12,30,25)
print(f'Hora personalizada: {hora_personalizada}\n')

#Operaciones con fechas
def operaciones_fechas():
    #sumar dias
    suma_day = fecha + timedelta(days=5)
    print(f'Sumar dias: {suma_day}')
    #suma de años
    tiempo2 = fecha + relativedelta(years = 2)
    #sumar 3 meses
    tiempo3 = fecha + relativedelta(months = 3)
    #SUma de horas
    tiempo4 = fecha_actual + timedelta(hours = 5)
    #Diferencia de dos fechas
    fecha_nacimiento = datetime.date(2000, 12, 10)
    fecha_calculada = fecha-fecha_nacimiento
    #Realizar calculos de año
    edad = fecha.year - fecha_nacimiento.year

    #Realizar la operacion
    print(f'sumar dias: {suma_day}\nSuna Año: {tiempo2}\nSuma Mes:{tiempo3}\nHoras: {tiempo4}\n')
    print(f'Fecha calculada: {fecha_calculada.days}\nEdad Actual: {edad} años')

if __name__ == '__main__':
    operaciones_fechas()
