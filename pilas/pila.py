import os
os.system('cls')
#Pilas en python desde cero
"""
Una pila en Python es una estructura de datos que sigue el principio LIFO (Last In, First Out), donde 
el último elemento en entrar es el primero en salir. Puedes implementarla fácilmente desde cero 
usando listas o la librería collections.deque.

🔹Conceptos básicos
Definición: Una pila es un contenedor donde las operaciones se realizan en un solo extremo llamado tope.

Operaciones principales:
Push: insertar un elemento en el tope.
Pop: retirar el elemento del tope.
Peek/Top: consultar el elemento en el tope sin retirarlo.
Modelo LIFO: Último en entrar, primero en salir. Ejemplo: apilar platos y retirar el último colocado.

"""
#Ejemplo basico
#Crear una lista vacia
pila= []
#Agregar elementos
pila.append(10)
pila.append(20)
pila.append(40)
pila.append(50)
pila.append(70)
#Imprimir los elementos de la pila
print(f'Elementos de la pila: {pila}')
for i in pila:
    if i > 30:
      print(f'Pilas Mayores de {i}')

#Retirar elemento de la pila
quitar= pila.pop()
print(f'Elemento quitado de la pila: {quitar}')
#Consultar el ultimo elemento sin retirarlo.
print(f'Consulta del ultimo elemento: {pila[-1]}')

#Forma2
#Implementación con collections.deque
from collections import deque
#Pila vacia
pila = deque()
# Push
pila.append("A")
pila.append("B")
pila.append("C")

print("Pila:", pila)  # deque(['A', 'B', 'C'])
#Consultar el ultimo elemento sin retirarlo.
print(f'Ultimo elemento sin retirar datos: {pila[-1]}')
#Quitar elemento de la pila
print("Elemento retirado:", pila.pop())  # C
print("Pila después del pop:", pila, '\n')     # deque(['A', 'B

#Ejemplo 3 de pilas usando clases
class Pila:
  def __init__(self):
    self.bateria= []

    #Verificar si la bateria esta vacia
  def esta_vacia(self):
    return len(self.bateria)==0

  #Agregar elemento a la pila
  def push(self, dato):
    self.bateria.append(dato)
  
  #Retirar elemento de la pila o tope
  def pop(self):
    #Verificar si la pila contiene informacion
    if not self.esta_vacia():
      return self.bateria.pop()
    else:
      raise IndexError('La pila esta vacia')

    #consultar elemnto de la pila sin retirarlo
  def peek(self):
      #Verificar si la pila no esta vacia
      if not self.esta_vacia():
        return self.bateria[-1]
      else:
        raise IndexError('La pila esta vacia')
    
    #Mostrar el numero de elemento de la pila
  def tamaño(self):
      return len(self.bateria)

#llamar a la clase pila para agregar la informacion correspondiente
pila = Pila()
#Agregar elemento a la pila
pila.push(10)
pila.push(20)
pila.push(30)
pila.push(50)
pila.push(80)
#consultar elemnto de la pila sin retirarlo
print(f'Tope Actual {pila.peek()}\n')
#Tamaño de la pila
print(f'Tamaño de la pila {pila.tamaño()}\n')
#Retirar elementos de la pila
print(f'Retirar elementos de la pila {pila.pop()}\n')
#Verificar si la pila esta vacia
print(f'La lista esta vacia: {pila.esta_vacia()}')
