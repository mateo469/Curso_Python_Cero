import os
os.system('cls')
#Herencia Multiple desde cero
"""
La herencia múltiple en Python permite que una clase derive de varias clases base al mismo tiempo,
 combinando sus atributos y métodos. Es muy útil para reutilizar código y crear objetos con  
 comportamientos mixtos, pero requiere entender el Method Resolution Order (MRO) 
 para evitar conflictos como el “diamond problem”.

🔑 Conceptos básicos
Herencia simple: Una clase hija hereda de una sola clase padre.
Herencia múltiple: Una clase hija hereda de dos o más clases padre.

Ventajas:

Reutilización de código.
Combinación de funcionalidades.
Flexibilidad en el diseño.

Desventajas:
Ambigüedad si dos clases tienen métodos con el mismo nombre.
Complejidad en el orden de resolución de métodos (MRO).

Mixins y buenas prácticas
Mixins: Clases pequeñas que aportan funcionalidades específicas (ej. LogMixin, AuthMixin).

Recomendaciones:

Usar herencia múltiple solo cuando sea necesario.
Preferir composición sobre herencia si la relación no es clara.
Documentar bien las clases para evitar confusión.

📊 Comparación rápida
Tipo de herencia	Uso principal	Complejidad	Ejemplo
Simple	Extender una clase base	Baja	class Perro(Animal)
Múltiple	Combinar comportamientos	Media/Alta	class Pato(Volador, Nadador)
"""
#Ejemplo basico
class Depredador:
    def cazar(self):
        print('Esta cazando')
class Presa:
    def huir(self):
        print('El animal se ha escapado')
class Aguila(Depredador):
    pass
class Conejo(Presa):
    def comer(self):
        print('El conejo esta comiento')
class Serpiente(Depredador,Presa):
    def comer(self):
        print('La serpiente esta comiento la presa que cazo')

#Imprimir los objetos
conejo = Conejo()
conejo.huir()
conejo.comer()
#Objeto del aguila
pajaro = Aguila()
pajaro.cazar()
#Objeto de la serpiente
culebra = Serpiente()
culebra.cazar()
culebra.comer()
culebra.huir()

#Ejemplo 2
class Volador:
    def mover(self):
        return "volando"
    def aterrizar(self):
        return "aterrizando"

class Nadador:
    def mover(self):
        return "nadando"
    def bucear(self):
        return "buceando"

class Pato(Volador, Nadador):
    def hablar(self):
        return "¡Cuac!"

donald = Pato()
print(donald.mover())      # "volando" → se usa Volador primero
print(donald.aterrizar())  # "aterrizando"
print(donald.bucear())     # "buceando"
print(donald.hablar())     # "¡Cuac!"
print(Pato.mro())#Obtiene todos los metodos de la clase padre

