#Repasaremos lo aprendido
import os
os.system('cls')
from datetime import datetime, time, timedelta
import locale
from dateutil.relativedelta import relativedelta 

fecha_actual = datetime.now()
fecha = fecha_actual.date
hora = fecha_actual.hour
minutos = fecha_actual.minute
segundos = fecha_actual.second
Milesegundos = fecha_actual.microsecond
mes = fecha_actual.month
año = fecha_actual.year
dia = fecha_actual.day

#Nombre del dia, mes
#configurar el idioma a español
locale.setlocale(locale.LC_TIME, 'es-MX.UTF-8')

nombre_day = fecha_actual.strftime('%A')
nombre_mes = fecha_actual.strftime('%B')

print('Fecha y hora actual ',fecha_actual)
print('hora actual ',hora)
print('Fecha actual ',fecha)
print(f'Minutos: {minutos}')
print(f'Segundos: {segundos}')
print(f'Milesegundos: {Milesegundos}')
print(f'MES: {mes}')
print(f'AÑO: {año}')
print(f'DIA: {dia}')
print(f'Nombre dia: {nombre_day}\nNombre Mes: {nombre_mes}\n')

import datetime
#Crear fechas personalizadas
fecha_personalizada = datetime.date(2000, 12,10)
print(f'Fecha personalizada: {fecha_personalizada}\n')
#Crear hora personalizada
hora_personalizada = datetime.time(12,30,25)
print(f'Hora personalizada: {hora_personalizada}\n')