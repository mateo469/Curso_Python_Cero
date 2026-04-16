#Ejemplo crear una tabla de multiplicar usando el bucle While
limite = range(1,11)
tabla = int(input('Que tablas quieres mutiplicar: \n'))
for num in limite:
    print(f'{tabla} X {num} = {tabla * num}')