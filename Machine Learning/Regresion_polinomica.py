import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score
import os
os.system('cls')
"""La regresión polinómica, al igual que la regresión lineal, utiliza la relación entre las variables x 
e y para encontrar la mejor manera de trazar una línea que pase por los puntos de datos.
¿Cómo funciona?
Python cuenta con métodos para encontrar relaciones entre puntos de datos y para trazar una línea 
de regresión polinómica. Le mostraremos cómo usar estos métodos en lugar de recurrir a la fórmula matemática.
En el ejemplo que se muestra a continuación, hemos registrado 18 coches mientras pasaban por una 
determinada cabina de peaje.
Hemos registrado la velocidad del coche y la hora del día en que se produjo el adelantamiento.

El eje x representa las horas del día y el eje y representa la velocidad:

"""
#Ejemplo basico de regresion
x = [1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
y = [100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]
plt.scatter(x,y, color='green', marker='v', alpha=0.6, s=12)
plt.xlabel('Horas')
plt.title('velocidad del coche y la hora del día', color='blue')
plt.grid(True)
plt.ylabel('Velocidad del coche')
plt.colorbar(label='Intensidad')
plt.show()

#eJEMPLO 2 Importa el modelo numpyy matplotlibluego dibuja la línea de regresión polinómica:

x = [1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
y = [100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]
#Dibujar la linea de regresion polinomica
mymodel = np.poly1d(np.polyfit(x,y,3))
myline= np.linspace(1,22,100)
plt.scatter(x,y, color='green', marker='v', alpha=0.6, s=12)
plt.plot(myline, mymodel(myline))
plt.title('REGRESION POLINOMICA')
plt.show()

"""R cuadrado
Es importante saber qué tan buena es la relación entre los valores de los ejes x e y; si no existe
ninguna relación, la regresión polinómica no se puede utilizar para predecir nada.
Esta relación se mide con un valor llamado coeficiente de determinación (r cuadrado).
El valor de r cuadrado oscila entre 0 y 1, donde 0 significa que no existe relación y 1 
significa que existe una relación del 100%.
Python y el módulo Sklearn calcularán este valor por ti; todo lo que tienes que hacer es proporcionarle los arrays x e y:
"""
#Ejmplo basico
x = [1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
y = [100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]

mymodel = np.poly1d(np.polyfit(x, y, 3))
speed = mymodel(17)
print(speed)