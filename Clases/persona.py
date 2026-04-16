import os
os.system('cls' if os.name == 'nt' else 'Clear')

#CLASES DESDE CERO

#Definir una clase y asignarle un nombre
class Persona:
    #Crear los constructores que guardan los atributos de la clae
    def __init__(self, nombre, apellido, edad):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
    
    #Crear un metodo para mostrar la iinformacion de la persona
    def datos_personales(self):
        return f'Nombre completo: {self.nombre} {self.apellido}\nEdad: {self.edad}'

    #Crear un metodo para saludar
    def saludar(self):
        print(f'Hola {self.nombre} como estas')

