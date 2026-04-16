import os
os.system('cls')
#Metodos especiales desde cero
"""""
En Python, los métodos especiales (también llamados dunder methods, porque empiezan y terminan con doble guion 
bajo __) son funciones predefinidas que puedes sobrescribir en tus clases para modificar su comportamiento.

Estos métodos permiten que tus clases se integren de manera más natural con las características del 
lenguaje, como operadores, conversiones de tipos, iteración, context managers, etc.

🔹 Categorías principales de métodos especiales en Python
1. Inicialización y Representación

__init__(self, ...) → Constructor, se ejecuta al crear el objeto.
__del__(self) → Destructor, se ejecuta al eliminar el objeto.
__str__(self) → Representación en cadena para humanos (print(obj)).
__repr__(self) → Representación oficial, útil para depuración (repr(obj)).
__format__(self, format_spec) → Controla format(obj) y f-strings.

2. Operadores Aritméticos

Permiten usar operadores como +, -, *, /, etc. con tus objetos.
__add__(self, other) → self + other
__sub__(self, other) → self - other
__mul__(self, other) → self * other
__truediv__(self, other) → self / other
__floordiv__(self, other) → self // other
__mod__(self, other) → self % other
__pow__(self, other) → self ** other

Y sus versiones “reflejadas” (__radd__, __rsub__, etc.) y de asignación (__iadd__, __imul__, etc.).

3. Comparaciones

__eq__(self, other) → self == other
__ne__(self, other) → self != other
__lt__(self, other) → self < other
__le__(self, other) → self <= other
__gt__(self, other) → self > other
__ge__(self, other) → self >= other

4. Conversión de Tipos

__len__(self) → len(obj)
__bool__(self) → bool(obj)
__int__(self) → int(obj)
__float__(self) → float(obj)
__complex__(self) → complex(obj)
__bytes__(self) → bytes(obj)

5. Acceso a Elementos (como listas o diccionarios)

__getitem__(self, key) → obj[key]
__setitem__(self, key, value) → obj[key] = value
__delitem__(self, key) → del obj[key]
__contains__(self, item) → item in obj

6. Iteración

__iter__(self) → Devuelve un iterador.
__next__(self) → Iteración paso a paso (next(obj)).

7. Gestión de Contexto (with)

__enter__(self) → Acciones al entrar al bloque with.
__exit__(self, exc_type, exc_val, exc_tb) → Acciones al salir del bloque.

8. Creación y Destrucción de Objetos

__new__(cls, ...) → Llamado antes de __init__, crea la instancia.
__del__(self) → Llamado cuando el objeto se destruye.

9. Otros útiles

__call__(self, *args, **kwargs) → Hace que el objeto sea “llamable” como una función.
__hash__(self) → Define el valor hash (set, dict keys).
__copy__ y __deepcopy__ → Controlan la copia de objetos.
"""
#Ejemplo simple