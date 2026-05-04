import os
os.system('cls')
#Encapsulamiento desde cero
"""
El encapsulamiento en Python es un principio de la programación orientada a objetos que permite 
proteger y controlar el acceso a los datos internos de una clase. Aunque Python no impone 
modificadores de acceso estrictos como Java o C++, utiliza convenciones de nombres y 
herramientas como @property para lograrlo.

🔑 Conceptos Clave del Encapsulamiento en Python
Definición:  
El encapsulamiento asegura que los atributos de un objeto estén protegidos contra modificaciones
 externas no controladas, manteniendo la integridad de los datos.

Convenciones de nombres:

Público: atributo → acceso libre.
Niveles de acceso en Python
Público: Atributos y métodos accesibles desde cualquier lugar. Es el comportamiento por defecto.
Ejemplo: self.nombre = "Ana"
Protegido (_): Se indica con un solo guion bajo inicial. Es una convención que le dice a otros 
programadores que el atributo es de uso interno o para subclases, aunque técnicamente 
sigue siendo accesible desde fuera.
Ejemplo: self._id = 123
Privado (__): Se indica con un doble guion bajo inicial. Esto activa un mecanismo llamado Name 
Mangling (deformación de nombres), que renombra el atributo internamente para dificultar 
su acceso directo desde fuera de la clase.
Ejemplo: self.__pin = "0000" 

Uso de Getters y Setters
Para interactuar con atributos privados de forma segura y controlada, se suelen utilizar métodos 
específicos o el decorador @property: 

Getter: Para obtener el valor de un atributo privado.
Setter: Para modificar el valor, permitiendo añadir validaciones (ej. evitar que una edad sea 
negativa)
"""
#Ejemplo basico
class Persona:
    def __init__(self,nombre,apellido,cuenta_bancaria,saldo_inicial):
        self.nombre=nombre
        self.apellido = apellido
       # Atributos privados (doble guion bajo)
        self.__cuenta_bancaria = cuenta_bancaria
        self.__saldo = saldo_inicial

    #crear un metodo privado
    def __metodo_privado(self):
        print('Soy metodo privado\n')

    #Crear los getter para obtener el valor del atributo privado
    def get_cuenta_bancaria(self):
        return self.__cuenta_bancaria
    def get_saldo(self):
        return self.__saldo

    #Agregar el setters para modificar el valor
    def set_cuenta_bancaria(self, cuenta_bancaria):
        self.__cuenta_bancaria = cuenta_bancaria
    def set_saldo(self, saldo_inicial):
        self.__saldo = saldo_inicial

#Instanciar los objetos de clases
persona1 = Persona('Jessica','Sanchez Sanchez',1928376374627,2000)
print(persona1.nombre)
persona1._Persona__metodo_privado()
#Modificar el saldo y cuenta
persona1.set_cuenta_bancaria(344345693845964) 
print(f"Nueva cuenta: {persona1.get_cuenta_bancaria()}\n")
#Nuevo saldo
persona1.set_saldo(499)
print(f'Saldo nuevo {persona1.get_saldo()}\n')



#Ejemplo de una cuenta bancaria
class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular          # público
        self._historial = []            # protegido
        self.__saldo = saldo_inicial    # privado

    @property
    def saldo(self):
        return self.__saldo

    @saldo.setter
    def saldo(self, cantidad):
        if cantidad >= 0:
            self._historial.append(f"Saldo anterior: {self.__saldo}, Nuevo saldo: {cantidad}")
            self.__saldo = cantidad
        else:
            print('Error: El saldo no puede ser negativo.')
    def __str__(self):
        return f"Cuenta de {self.titular} - Saldo: ${self.__saldo}"
    
#INSTANCIAR LOS OBJETOS
cuenta = CuentaBancaria('Lopez',5000)
print(cuenta.titular)
print(cuenta.saldo)
#codificar el saldo
cuenta.saldo = 4500  # Se registra en historial
cuenta.saldo = -10   # Saldo inválido
# Opción A: Print directo (gracias a __str__)
print(cuenta) 
#Historial 
print(f'Historial {cuenta._historial}')

#Ejemplo

