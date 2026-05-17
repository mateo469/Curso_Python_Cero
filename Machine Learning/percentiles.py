import os
os.system('cls')
import numpy as np
import pandas as pd
import statistics

ages = [5,31,43,48,50,41,7,11,15,39,80,82,32,2,8,6,25,36,27,61,31]

#usar el percentil
x = np.percentile(ages, 75)
print(f'Imprimir el percentil: {x}')

#Ejemplo 2 de percentiles usando numpy
edad = [2,4,9,12,15,20,25,6,9,33,44,55,66,18,37,77,81,84]
#Calcular multiples percentiles
y = np.percentile(edad, [25, 50, 75])
print(f'Percentil de edad: {y}')

#Quantiles.
# Crear una serie de datos
serie = pd.Series([10, 20, 30, 40, 50, 60, 70, 80, 90, 100])
# Calcular el percentil 90
per_90 = serie.quantile(0.9)
print(f'Percentil 90: {per_90}')

#Quantiles statistics
datos = [10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
# n=100 divide los datos en 100 grupos, devolviendo 99 valores de corte
percentiles = statistics.quantiles(datos, n=100)
print(f'Puntos del cortes del percentil: {percentiles[:5]}')