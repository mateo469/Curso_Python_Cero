#Importar la clase persona para imprimir los objetos
from persona import Persona

import os
os.system('cls')

#Importar los objetos a mostrar
persona1 = Persona('Estrella Anahi','Alvarez Garcia',28)
persona1.saludar()
print(persona1.datos_personales())
#Mostrar solo el nombre
print(persona1.nombre)