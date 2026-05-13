import os
os.system('cls')
#Abstraccion en python desde cero
"""""
La abstracción en Python (y en la programación orientada a objetos en general) es un principio que permite 
ocultar los detalles internos de implementación y mostrar únicamente lo necesario para el uso de un objeto
o clase. El objetivo es simplificar el uso del código y centrarse en lo esencial.

🧠 ¿Qué es la abstracción?
La abstracción consiste en ocultar la complejidad interna de una funcionalidad y exponer solo lo
necesario. Es como usar un auto: no necesitas saber cómo funciona el motor, solo cómo acelerar o frenar.

1. Clases Abstractas 
Es una clase que no se puede instanciar directamente (no puedes crear un "objeto" de ella). Su 
función es servir de plantilla para otras clases. 
2. Métodos Abstractos
Son métodos definidos en la clase abstracta que no tienen código (implementación). Obligan a 
cualquier clase hija a escribir su propia versión de ese método
"""""
#Ejemplo basico
from abc import ABC, abstractmethod

class Vehiculos(ABC):
    @abstractmethod
    def encender(self):
        pass
    @abstractmethod
    def avanzar(self):
        pass
#Crear una clase hija llamada coche
class Coche(Vehiculos):
    def encender(self):
        print('El coche esta encendido')
        
    def avanzar(self):
        print('El coche esta avanzando')
 
#Crear una clase hija llamada trailer
class Trailer(Vehiculos):
    def encender(self):
        print('El Trailer esta encendido')
        
    def avanzar(self):
        print('El Trailer esta avanzando\n')
    
class Moto(Vehiculos):
    def encender(self):
        print('la moto esta encendido')
        
    def avanzar(self):
        print('La moto esta avanzando')

#Imprimir los objetos
datos = [Coche(),Trailer(),Moto()]
#Imprimir la informacion usando un for
for i in datos:
    i.encender()
    i.avanzar()


#Ejemplo 2
class Animal:
    def __init__(self, nombre):
        self.nombre = nombre

    @abstractmethod
    def hacer_sonido(self):
        """Método abstracto - debe ser implementado por las clases hijas"""
        pass

    @abstractmethod
    def moverse(self):
        pass

     #Disponible para todos
    def dormir(self):
        return f'\n{self.nombre} esta durmiento'

#Class Perro
class Perro(Animal):
    def hacer_sonido(self):
        return f'{self.nombre} ladra guuao'
    def moverse(self):
        return f"{self.nombre} está corriendo"

class Gato(Animal):
    def hacer_sonido(self):
        return f"{self.nombre} dice: ¡Miau!"
    
    def moverse(self):
        return f"{self.nombre} está caminando sigilosamente"
    
# Uso
firulais = Perro("Firulais")
misifu = Gato("Misifu")

print(firulais.dormir())
print(firulais.moverse())
print(firulais.hacer_sonido())

#Imprimir las funciones del gato
print(misifu.dormir())
print(misifu.moverse())
print(misifu.hacer_sonido())