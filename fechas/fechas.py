import os
os.system('cls' if os.name == 'nt' else 'clear')
from datetime import datetime, time, timedelta,date
from dateutil.relativedelta import relativedelta 
import locale

#Trabajaremos con fechas
hoy = datetime.now()
print(f'Fecha actual: {hoy}')
#Mostrar solo la fecha
fecha = hoy.date()
print(f'Mostrar solo la fecha: {fecha}')
#Mostrar solo la hora actual
hora_actual = hoy.time()
print(f'Hora Actual: {hora_actual}')
#Cambiar el formato de fechas
formato_fecha= hoy.strftime("%d/%m/%y %H:%M:%S")
print(f'\nFormato de fecha cambiado: {formato_fecha}')

#Cambiar el formato de fecha
formato = hoy.strftime("%d/%m/%Y")
print(f'Formato de fecha cambiado: {formato}')

#Cambiar el formato de fecha a español
locale.setlocale(locale.LC_TIME, 'es-Mx.UTF-8')
formato = hoy.strftime("%A %d de %B de %Y")
print(f'Formato a español: {formato}\n')

#Operaciones con fechas
def operaciones():
    #Sumar dias
    dias_sum = hoy + timedelta(days=2)
    ayer = hoy - timedelta(days=1)
    print(f'sumar dias: {dias_sum}\nAyer: {ayer}\n')
    sum_año = hoy + relativedelta(years=10)
    sum_mes = hoy + relativedelta(months=4)
    sum_hora = hoy + relativedelta(hours=5)
    print(f'Años futuros: {sum_año}\nMes Futuro: {sum_mes}\nHoras futuras: {sum_hora}\n')
    
if __name__== '__main__':
    operaciones()

#----------------FECHA Y HORA PERSONALIZADA
import datetime
#Fecha personalizada
fecha_personalizada = datetime.date(2025,12,9)
#Hora personalizada
hora_personal = datetime.time(3,19,45)
print(f'Fecha Personalizada: {fecha_personalizada}\nHora Personalizada: {hora_personal}\n')

#calcular mi edad y los dias vividos
fecha_nacimiento = datetime.date(2000,12,10)
#DIas vividos
fecha_calculada = fecha-fecha_nacimiento
#Edad actual
edad = fecha.year - fecha_nacimiento.year
print(f'Dias vividos: {fecha_calculada.days}\nEdad Actual: {edad}\n')

#-------------------TEXTOS A FECHAS----------------------------------
#concatenacion de cadenas de texto a fechas
texto = "12/04/2026 14:40:00"
fecha = datetime.datetime.strptime(texto, "%d/%m/%Y %H:%M:%S")
print(f'Texto a fecha y Hora: {fecha}')

#Convertir texto a fechas
fecha_str = "12/04/2000"
fecha_convert = datetime.datetime.strptime(fecha_str, "%d/%m/%Y").date()
print(f'\nFecha convertida: {fecha_convert}\n')

#Convertir texto a hora
hora_str = '20:52:00'
hora_convert = datetime.datetime.strptime(hora_str, "%H:%M:%S").time()
print(f'DE texto a Hora: {hora_convert}\n')

#Ejemplo 
texto = "viernes 10 abril 2026"
date_es_mx = datetime.datetime.strptime(texto, "%A %d %B %Y")
print(f'Fecha Español Personalizada: {date_es_mx}')