import os
os.system('cls')

#HERENCIA MULTIPLE EN PYTHON
"""
La herencia multinivel en Python ocurre cuando una clase hereda de otra que a su vez hereda de una 
tercera, formando una cadena jerárquica. Es útil para organizar jerarquías lógicas, pero 
requiere entender el orden de resolución de métodos (MRO) para evitar confusiones.

🔑 Concepto de Herencia Multinivel
Definición: Una clase hija hereda de una clase padre, que a su vez hereda de otra clase superior.

Ejemplo clásico: ClaseA → ClaseB → ClaseC.

Ventaja: Permite extender funcionalidades paso a paso, reutilizando código.
Riesgo: Puede complicar el diseño si la jerarquía es demasiado profunda.
"""
#Ejemplo basico
#Clase base
class Animal:
    def comer(self):
        print('El animal esta comiendo')
# Clase intermedia
class Mamifero(Animal):
    def amamantar(self):
        print("El mamífero amamanta a sus crías")

# Clase derivada final
class Perro(Mamifero):
    def ladrar(self):
        print("El perro ladra")

dog = Perro()
dog.amamantar()
dog.ladrar()
dog.comer()

#Ejemplo 2
class serVivo():
    vivo = True
    def respirar(self):
        print('Esta respirando')
        
class Animal(serVivo):
    def comer(self):
        print('Este animal esta comiendo')
        
class Perro(Animal):
    def ladra(self):
        print('Este perro esta ladrando')
        
#Imprimir los objeto
perro = Perro()
perro.respirar()
perro.comer()
perro.ladra()
print(perro.vivo)

animal = Animal()
animal.respirar()
animal.comer()
print(animal.vivo)

#Sobrescritura de métodos y uso de super()
class Vehiculo:
    def mover(self):
        print('\nEl vehiculo se mueve')
class Coche(Vehiculo):
    def mover(self):
        print('el coche tiene 4 llantas')
class Deportivo(Coche):
    def mover(self):
        super().mover()   #LLama al metodo coche
        print('El deportivo acelera')
d = Deportivo()
d.mover()
