#Aplicar lo aprendido de matplotlib
import os
os.system('cls' if os.name== 'nt' else 'clear')
#Importar las librerias que vamos a utilizar
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

#Ejemplo basico de graficar
x = [1, 2, 3, 4, 5]
y = [4, 7, 8, 10, 13]
#Crear un grafico simple de linea
plt.figure(figsize=(7,4))
plt.plot(x, y, 
         color='red',      # color de la línea
         marker='o',       # marcador en puntos
         linestyle='--',   # estilo de línea (--, -, :, etc.)
         linewidth=2,      # ancho de línea
         markersize=8)  #Tamaño de marcador

plt.xlabel('Eje x')
plt.ylabel('Eje y')
plt.yscale('log')
plt.xticks(rotation=45)#Rotacion del eje x
#plt.xlim(0, 10)#Establece los limites manualmente
#plt.annotate('hol', xy=(x,y))# - añadir anotaciones
plt.grid(True)
plt.show()

#Ejemplo 2 con una grafica de dispersion
plt.figure(figsize=(8,7))
plt.scatter(x, y, color='purple')
plt.title('Grafica de dispersion')
plt.show()


#Grafica de barras
estado =  ['Veracruz','Tabasco','Chiapas','Jalisco','Puebla']
poblacion= [100000,950000,500000,900000,1200000]
plt.figure(figsize=(5,4))
plt.bar(estado,poblacion, color='green',edgecolor='red')
plt.title('Grafico de Barras horizontal')
plt.xlabel('Estado')
plt.ylabel('Poblacion')
plt.grid(True)
plt.tight_layout() 
plt.legend()
plt.xticks(rotation=45)
plt.show()

#Graficos multiples
plt.subplot(2,2,1)
plt.plot([1,2,3],[4,5,6])
plt.title('GRAFICO 1')

#Grafico 2
plt.subplot(2,2,2)
plt.scatter([1, 2, 3], [6, 5, 4])
plt.title('GRAFICO 2')

plt.subplot(2,2,3)
plt.plot([1, 2, 3], [3, 2, 1])
plt.title('GRAFICO 3')
plt.tight_layout()
plt.show()

#Crear un grafico de pastel
lenguaje = ['Python', 'JavaScript', 'Java', 'C++', 'Otros']
porcentajes = [45, 20, 15, 10, 10]
colores = ['#ff9999', '#66b3ff', '#99ff99', '#ffcc99', '#c2c2f0']
plt.figure(figsize=(6,5))
plt.pie(porcentajes, labels=lenguaje, 
colors=colores, 
startangle=90, 
autopct="%1.1f%%", explode=(0.1,0,0,0,0),
)
plt.legend(labels=lenguaje, loc='best')
plt.title('Grafico de pastel')
plt.show()