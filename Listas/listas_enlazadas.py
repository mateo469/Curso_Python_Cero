import os
os.system('cls')

#Listas enlazadas en python desde cero
"""
Una lista enlazada es, como su nombre indica, una lista cuyos nodos están conectados entre sí. 
Cada nodo contiene datos y un puntero. La forma en que se conectan es que cada nodo apunta a 
la ubicación en la memoria donde se encuentra el siguiente nodo.
🔑 Concepto básico
Lista enlazada: colección de nodos conectados por referencias.

Nodo: contiene un valor y un puntero al siguiente nodo.

Head: primer nodo de la lista.

Tail: último nodo, cuya referencia es None (o al head en listas circulares).
"""
#Ejemplo basico de lista enlazadas
class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None

#Insertar registros
def insertar_inicio(self, dato):
    nuevo = Nodo(dato)
    nuevo.siguiente = self.cabeza
    self.cabeza = nuevo

def insertar_final(self, dato):
    nuevo = Nodo(dato)
    if not self.cabeza:
        self.cabeza = nuevo
        return
    
    actual = self.cabeza
    while actual.siguiente:
        actual = actual.siguiente
    
    actual.siguiente = nuevo

#Recorresr la lista
def recorrer(self):
    actual = self.cabeza
    while actual:
        print(actual.dato)
        actual = actual.siguiente

#Eliminar Nodos
def eliminar(self, dato):
    actual = self.cabeza
    
    if actual and actual.dato == dato:
        self.cabeza = actual.siguiente
        return
    
    previo = None
    while actual and actual.dato != dato:
        previo = actual
        actual = actual.siguiente
    
    if actual:
        previo.siguiente = actual.siguiente

lista = ListaEnlazada()

lista.insertar_inicio(3)
lista.insertar_inicio(1)
lista.insertar_final(5)

lista.recorrer()