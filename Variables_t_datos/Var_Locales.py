# Ejemplo de Variables Locales en Python

def funcion_ejemplo():
    # Esta variable 'mensaje' es LOCAL a la función
    mensaje = "Hola, soy una variable local"
    print(f"Dentro de la función: {mensaje}")

# Llamamos a la función
funcion_ejemplo()

# Intentar acceder a 'mensaje' aquí afuera causaría un error
# porque 'mensaje' solo existe dentro de 'funcion_ejemplo'
try:
    print(mensaje)
except NameError as e:
    print(f"Error fuera de la función: {e}")

print("\n--- Ejemplo 2: Variables locales separadas ---")

def funcion_A():
    variable = "Soy de A"
    print(f"En funcion_A: {variable}")

def funcion_B():
    variable = "Soy de B"
    print(f"En funcion_B: {variable}")

# Cada función tiene su propia variable 'variable' sin interferir con la otra
funcion_A()
funcion_B()