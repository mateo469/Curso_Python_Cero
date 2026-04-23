
"""
El encadenamiento de métodos en Python permite aplicar varias transformaciones a un objeto en una 
sola línea, usando la notación de punto (.). Esto hace el código más compacto, legible y 
eficiente, siempre que los métodos devuelvan objetos sobre los que se puedan seguir
 aplicando operaciones.

🔗 ¿Qué es el encadenamiento de métodos?
Definición: Es la práctica de llamar varios métodos consecutivos sobre un mismo objeto.

Sintaxis: objeto.metodo1().metodo2().metodo3()
"""
#ejemplo basico
class Automovil:
    def __init__(self, marca, modelo, velocidad,estado):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad
        self.estado = estado # Usamos el valor que pasas al crear el objeto
    def encender_apagado(self,estado):
        if estado == True:
            print(f'El {self.marca} está encendido')
        else:
            print(f'El {self.marca} está apagado')
        return self
    def avanzar(self):
        print(f'El auto {self.marca} va a una velocidad de {self.velocidad} KM por horas')
        return self
    #Metodo de enfrenar
    def detener(self):
        print(f'El auto {self.marca} se ha detenido')
        return self
#Instanciar los objetos para el encadenamiento de metodos
coche = Automovil('Toyota','Hillux',100,1)
coche.encender_apagado(True).detener()\
    .avanzar()

#Ejemplo 2 de encadenamiento de metodos
class Usuario:
    def __init__(self):
        self.nombre = ''
        self.edad = 0
        self.rol = ''
    
    def set_nombre(self, nombre):
        self.nombre = nombre
        return self
    
    def set_edad(self, edad):
        self.edad = edad
        return self

    def set_rol(self, rol):
        self.rol = rol
        return self

    def mostrar(self):
        print(f"\nNombre: {self.nombre}, Edad: {self.edad}, Rol: {self.rol}")
        return self
u = Usuario()
u.set_nombre("Ana").set_edad(25).set_rol("Admin").mostrar()

#Ejemplo 3 
class Computadora:
    def __init__(self):
        self.modelo = ""
        self.ram = 0
        self.disco = ""

    def set_modelo(self, modelo):
        self.modelo = modelo
        return self

    def set_ram(self, ram):
        self.ram = ram
        return self

    def set_disco(self, disco):
        self.disco = disco
        return self

    def mostrar(self):
        print(f"\nModelo: {self.modelo}, RAM: {self.ram}GB, Disco: {self.disco}")
        return self
#Instanciar los objetos
compu = Computadora()
compu.set_modelo("Dell OptiPlex").set_ram(16).set_disco("SSD 512GB").mostrar()