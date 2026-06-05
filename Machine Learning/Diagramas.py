import os
os.system('cls')
#Aprenderemos acerca de los diagramas en el aprendizaje automatico a como se crear y para que sirven
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

#Crear los datos a mostrar
x = [5,7,8,7,2,17,2,9,4,11,12,9,6]
y = [99,86,87,88,111,86,103,87,94,78,77,85,86]
#Crear el grafico de dispersion donde se van a mostrar los datos
plt.scatter(x,y, color='green',
s=20, marker='v', alpha=0.7)
plt.ylabel('Eje y')
plt.xlabel('Eje x')
plt.title('Grafico de dispersion', color='purple')
plt.colorbar(label='intensidad')
plt.show()

#Ejemplo 2 usando numpy
x = np.random.normal(5.0,1.0,1000)
y = np.random.normal(10.0,2.0,1000)
#Crear el grafico de dispersion donde se van a mostrar los datos
plt.scatter(x,y, color='green',
s=20, marker='v', alpha=0.7)
plt.ylabel('Eje y')
plt.xlabel('Eje x')
plt.title('Grafico de dispersion', color='purple')
plt.colorbar(label='intensidad')
plt.show()

#Linea de regresion lineal
x = [5,7,8,7,2,17,2,9,4,11,12,9,6]
y = [99,86,87,88,111,86,103,87,94,78,77,85,86]

slope, intercept, r, p, std_err = stats.linregress(x, y)
def myfunc(x):
  return slope * x + intercept
mymodel = list(map(myfunc, x))

plt.scatter(x, y)
plt.plot(x, mymodel)
plt.show()