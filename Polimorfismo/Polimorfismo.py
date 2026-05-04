import os
os.system('cls' if os.name== 'nt' else 'clear')
#Polimorfismo desde cero
"""
El polimorfismo en Python es la capacidad de usar la misma interfaz o método en distintos objetos,
 obteniendo resultados diferentes según la implementación de cada uno. Esto se logra
  principalmente mediante herencia, duck typing y el uso de typing.Protocol, lo que hace que
   Python sea más flexible que otros lenguajes orientados a objetos.

🔑 Conceptos Clave del Polimorfismo en Python
Definición: Permite que diferentes clases respondan al mismo método de manera distinta.

Herencia clásica: Una clase base define un método y las subclases lo sobrescriben.

Duck typing: “Si camina como pato y hace cuac como pato, es un pato”. No importa la clase, 
solo que tenga el método requerido.

Protocolos (typing.Protocol): Formalizan contratos de métodos sin necesidad de herencia 
estricta, ayudando al tipado estático.

Sobrecarga de operadores: Python permite redefinir métodos especiales como __add__, __str__, etc.,
 para dar comportamientos distintos según el tipo de objeto.

Tipos de polimorfismo en Python
Polimorfismo de funciones
Funciones que aceptan distintos tipos (len, print, etc.)
Polimorfismo de métodos (sobreescritura)
Clases hijas redefinen métodos de la clase padre.
Duck typing (“si camina como pato…”)
Python no exige tipos, solo que el objeto tenga el método necesario.
"""

#Ejemplo basico de polimorfismo
class Animal:
    def __init__(self,tipo,sonido):
        self.nombre = tipo
        self.sonido = sonido
     #crear u metodo para hacer sonido
    def hacer_sonido(self):
        print(f'El animal {self.nombre} es de tipo {self.tipo} hace el siguiente sonido {self.sonido}')
#clase perrro
class Perro(Animal):
    tipo = 'perro'

class Vaca(Animal):
    tipo = 'vaca'

#Instanciar los objetos
perro1 = Perro('Toby','guuao')
cow = Vaca('momia','muuu!')
perro1.hacer_sonido()
cow.hacer_sonido()

#Ejemplo 2
class Gato:
    def tipo_sound(self):
        return 'Miao'
class Pato:
    def tipo_sound(self):
        return 'CUaa!'
def sonido_animal(animal):
    print(animal.tipo_sound())
#Instanciar los objetos
cat = Gato()
patito = Pato()
sonido_animal(cat)
sonido_animal(patito)