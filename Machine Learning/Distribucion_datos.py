import os
os.system('cls' if os.name == 'nt' else 'clear')
import numpy as np
import matplotlib.pyplot as plt
#Distribucion de datos
#Ejemplo basico
x= np.random.uniform(0.0,5.0,250)
#Crear un histograma para mostrar la informacion
plt.hist(x,12)
plt.title('Distribucion de datos',color='red', fontsize=14)
plt.grid(True)
plt.show()

#Vamos aprender la distribucion normal de datos
dato = np.random.normal(5.0,1.0,100000)
#Mostrar los datos en el histograma
plt.hist(dato,100, color='orange')
plt.title('Distribucion de datos normal', color='purple')
plt.show()