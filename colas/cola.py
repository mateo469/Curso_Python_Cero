import os
os.system('cls')
#Colas desde cero
"""
Las colas (o queues) en Python son estructuras de datos que siguen el principio FIFO (First-In, 
First-Out): el primer elemento en llegar es el primero en salir. Imagínalo como la fila del 
supermercado
Enqueue: Agrega un nuevo elemento a la cola.
Dequeue: Elimina y devuelve el primer elemento (el que está al frente) de la cola.
Mirar: Devuelve el primer elemento de la cola.
isEmpty: Comprueba si la cola está vacía.
Tamaño: Encuentra el número de elementos en la cola.

"""
#Ejemplo basico forma 1 
cola = ['ana','Martha']
#Agregar elementos
cola.append('luis')
cola.append('estrella')
#desencolar de forma manual
quitar = cola.pop(0)
print(f"Quedan en fila: {quitar}\n") 
print(f'Lista: {cola}')

#Forma 2 usando collections
from collections import deque
#Iniciar cola
cola = deque(['Jose'])
#Agregar elemento a la cola
cola.append('Luna')
cola.append('Catalina')
cola.append('domenica')
# Quitar (izquierda)
print(f'\nCola quitada: {cola.popleft()}')
print(f'Cola Iniciada: {cola}')
print(cola[0])    
#Tamalo de la cola
tamaño = len(cola)
print(f'Tamaño de la cola: {tamaño}')
isEmpty = not bool(cola)
print(f"Verificar si la cola esta vacia: {isEmpty}\n")

#Ejemplo 2 de collections
from queue import Queue

cola = Queue()

cola.put("A")  # Encolar
cola.put("B")
cola.put("C")

print(cola.get())   # Desencolar → A
print(cola.queue[0]) # Frente → B
print(cola.qsize()) # Tamaño → 2

#forma 3 de colas usando clases
class Cola:
    def __init__(self):
        self.items =[]
    #Verificar si la cola esta vacia
    def esta_vacia(self):
        return len(self.items) == 0

    #Agregar elementos a la cola
    def encolar(self,elemento):
        self.items.append(elemento)#agrega elemento a la cola

    #desencolar quitar elementos
    def desencolar(self):
        if self.esta_vacia():
            return "La cola está vacía"
        return self.items.pop(0)  # elimina el primero

    def ver_frente(self):
        if self.esta_vacia():
            return "La cola está vacía"
        return self.items[0]

    def tamaño(self):
        return len(self.items)
#INstanciar los objetos
cola = Cola()
cola.encolar(8)
cola.encolar('Hola Mundo')
cola.encolar(10)
cola.encolar(7)

print(f"Elemento sacado: {cola.desencolar()}") # Debería ser 8
print(f"Nuevo frente: {cola.ver_frente()}")    # Debería ser 10
print(f"Tamaño actual: {cola.tamaño()}")  

    