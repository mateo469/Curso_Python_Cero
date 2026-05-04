#Aprenderemos desde ceros obre el metodo super() en python
#Usaremos la herencia para calcular el area de las figuras
import math
import os
os.system('cls')

"""
En Python, super() es una función incorporada que se usa principalmente en herencia 
de clases. Su propósito es permitirte llamar métodos de una clase padre sin tener que referirte 
directamente al nombre de esa clase. Esto hace que tu código sea más flexible y fácil 
de mantener, especialmente cuando trabajas con herencia múltiple.

🔑 Conceptos clave
super() devuelve un objeto temporal que delega llamadas de métodos a la clase padre.

Se usa comúnmente dentro de métodos como __init__ para inicializar correctamente la clase base.

Facilita la herencia múltiple porque respeta el Method Resolution Order (MRO), es decir, 
el orden en que Python busca métodos en la jerarquía de clases.
"""
#Ejemplo basico
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
        print(f"Soy un animal llamado {self.nombre}")

class Perro(Animal):
    def __init__(self, nombre, raza):
        # Llamamos al constructor de la clase padre
        super().__init__(nombre)
        self.raza = raza
        print(f"Soy un perro de raza {self.raza}")
# Uso
p = Perro("Firulais", "Labrador")

class FiguraGeometrica:
    def calcular_area(self):
        NotImplementedError("Este metodo debe ser implementado por las subclases. ")
        
class Rectangulo(FiguraGeometrica):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    
    def calcular_area(self):
        return self.base * self.altura

class Triangulo(Rectangulo):
    def __init__(self, base, altura):
        super().__init__(base, altura)
    
    def calcular_area(self):
        return (self.base * self.altura) / 2

class Cubo(FiguraGeometrica):
    def __init__(self, lado):
        self.lado = lado
        
    def calcular_area(self):
        return 6 * self.lado ** 2

class Circulo(FiguraGeometrica):
    def __init__(self, radio):
        self.radio = radio
        
    def calcular_area(self):
        return math.pi * self.radio ** 2


#Imprimir los objetos del rectangulo
# Imprimir los resultados
rectangulo = Rectangulo(10, 20)
print(f"Área del rectángulo: {rectangulo.calcular_area()}") 
#Imprimir resultado del triangulo
triangulo = Triangulo(10, 20)
print(f'Area del Triangulo: {triangulo.calcular_area()}')
#Cubo
cubo = Cubo(10)
print(f"Área superficial del cubo: {cubo.calcular_area()}")
#Circulo
circulo = Circulo(10)
print(f"Área del círculo: {circulo.calcular_area():.2f}")