#eJEmplo calcular el area de las siguientes figuras
import os
os.system('cls')

from abc import ABC, abstractmethod
import math

class Figura(ABC):

    @abstractmethod
    def calcular_area(self):
        return NotImplementedError('Utilizado para las demas clase para realizar la operacion')

class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    
    def calcular_area(self):
        return math.pi * (self.radio ** 2)

class Rectangulo(Figura):
    def __init__(self,base,altura):
        self.base = base
        self.altura = altura
    #Calcular el area de un rectangulo
    def calcular_area(self):
        return self.base * self.altura

circulo = Circulo(5)
rectang = Rectangulo(10,6)
print(circulo.calcular_area())
print(rectang.calcular_area())