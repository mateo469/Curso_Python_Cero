# Definición de una variable global
mensaje_global = "Hola, soy una variable global"

def leer_global():
    # Podemos acceder a variables globales dentro de funciones
    print(f"Desde dentro de la función: {mensaje_global}")

def intentar_modificar_sin_global():
    # Si intentamos asignar valor sin 'global', Python crea una variable local nueva
    mensaje_global = "Soy una variable local nueva"
    print(f"Dentro de intentar_modificar: {mensaje_global}")

def modificar_con_global():
    # Usamos la palabra clave 'global' para indicar que queremos usar la variable externa
    global mensaje_global
    mensaje_global = "He sido modificada globalmente"
    print(f"Dentro de modificar_con_global: {mensaje_global}")

# 1. Acceso simple
print("--- 1. Acceso a variable global ---")
leer_global()
print(f"Fuera de la función: {mensaje_global}\n")

# 2. Variable Local vs Global (sin keyword global)
print("--- 2. Intentando modificar sin 'global' ---")
intentar_modificar_sin_global()
print(f"Fuera de la función (el valor no cambió): {mensaje_global}\n")

# 3. Modificación real (con keyword global)
print("--- 3. Modificando con 'global' ---")
modificar_con_global()
print(f"Fuera de la función (el valor cambió): {mensaje_global}")

#Ejemplo practico
var_global = 'Soy Global'
def variable_global():
    var_global = 'Era Global, me converti a local'
    print(var_global)
variable_global()
print(var_global)