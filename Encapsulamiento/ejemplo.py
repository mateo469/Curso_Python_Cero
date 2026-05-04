#Ejemplo practico de encapsulamiento
import os
os.system('cls')
#Crear la clase persona
class Persona:
    def __init__(self,nombre,edad):
        self.__nombre = nombre
        self.__edad = edad
    def get_edad(self):
        return self.__edad
    #setters para edad
    def set_edad(self,nueva_edad):
        if nueva_edad >=0:
            self.__edad = nueva_edad
        else:
            print("Edad inválida")
p = Persona("Juan", 20)
print(p.get_edad())  # 20
p.set_edad(-5)       # Edad inválida                                                                                                                                                                                          

#Forma 2
class Persona:
    def __init__(self, nombre, edad):
        self.__nombre = nombre
        self.__edad = edad

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, nueva_edad):
        if nueva_edad >= 0:
            self.__edad = nueva_edad
        else:
            print("Edad inválida")
p1 = Persona("Juan", 30)
print(p1.edad)   # getter
p1.edad = 30     # setter válido
p1.edad = -10    # setter inválido