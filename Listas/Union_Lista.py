import os
os.system("cls")

#Aprenderemos a unir listas
lista1 = ['a', 'b', 'c', 'd']
lista2 = ['Hola', 'Maria', 'Salome', 'jessica']
lista3 = [1,2,3,4,5,6]
union =[lista1, lista2, lista3]
#Aceder a un elemento
print(union[2][2])

unir = lista1 + lista2 + lista3


#recorrer union de listas
for i in enumerate(unir):
    print(f'Lista recorrida {i}')
print('-----------------------------------')

lista_1 = ['a', 'b', 'c','d']
lista_2 = ['Fernanda', 'Antonia', 'Vero']
lista_1.extend(lista_2)
print(lista_1)