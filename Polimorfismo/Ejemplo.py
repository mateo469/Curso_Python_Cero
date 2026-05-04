#Ejercicio de polimorfismo desde cero
class Animal:
    def sonido(self):
        raise NotImplementedError('debe implimentar el motodo de hacer_sound()')
class Perro(Animal):
    def sonido(self):
        return '!Guau!'
class Gato(Animal):
    def sonido(self):
        return 'MIauuu'
class Robot:
    def sonido(self):
        return "Beep bop"
#Instanciar los objetos para imprimir
datos = [Perro(),Gato(),Robot()]
#Crear un metodo for para imprimir la informacion
for i in datos:
    print(i.sonido())

#Ejemplo 2
# Con polimorfismo - más flexible
class Perro:
    def sonido(self):
        return "Guau"

class Gato:
    def sonido(self):
        return "Miau"

class Pato:
    def sonido(self):
        return "Cuac"

# Función que usa polimorfismo
def hacer_sonar(animal):
    print(animal.sonido())

# Todos se usan igual aunque sean clases diferentes
perro = Perro()
gato = Gato()
pato = Pato()

hacer_sonar(perro)  # Guau
hacer_sonar(gato)   # Miau
hacer_sonar(pato)   # Cuac