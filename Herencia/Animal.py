class Animal:
    def __init__(self,tipo,nombre):
        self.tipo= tipo
        self.nombre= nombre

    #Crear un metodo que muestre el tipo de animal
    def tipo_animal(self):
        print(f'Tipo de animal: {self.tipo} nombre: {self.nombre}')

#Crear mi clase perro que hereda de la clase padre animal
class Perro(Animal):
    def __init__(self,tipo,nombre,color,raza):
        super().__init__(color,nombre)
        self.color = color
        self.raza = raza

#Imprimir los objetos de clases


     