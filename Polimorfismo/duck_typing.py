#Duck Typing (tipado pato)
#Python usa duck typing: "Si camina como pato y suena como pato, entonces es un pato".

#Ejemplo basico
class Pajaro:
    def volar(self):
        return 'Vuela Alto'
class Avion:
    def volar(self):
        return 'Vuela con motores'
class Superheroe:
    def volar(self):
        return 'Vuela con capas\n'
#Crear un metodo ara hacer volar
def hacer_volar(empezar):
    print(empezar.volar())

#Importar los objetos
pajaro = Pajaro()
nave = Avion()
heroe = Superheroe()
#Imprimir la informacion
hacer_volar(pajaro)
hacer_volar(nave)
hacer_volar(heroe)

#Polimorfismo con métodos especiales
class Punto:
    def __init__(self, x, y):
        self.x = x
        self.y = y
    def __str__(self):
        return f'({self.x}, {self.y})'
    ## Sobrescribir el operador + (polimorfismo con operadores)
    def __add__(self,otro):
        return Punto(self.x + otro.x, self.y + otro.y)
## Uso del polimorfismo con métodos especiales
p1 = Punto(3,5)
p2 = Punto(4,5)
#Imprimir
print(p1)
print(p1 + p2)