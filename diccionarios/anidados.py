import os
os.system('cls')
"""
Los diccionarios anidados (nested dictionaries) en Python son diccionarios que contienen otros
 diccionarios como valores. Se usan para representar datos estructurados o jerárquicos 
 (por ejemplo: usuarios, productos, configuraciones, JSON, etc.).
"""
#Ejemplo basico
estudiantes = {
    "001": {
        "nombre": "Ana",
        "edad": 20,
        "carrera": "Ingeniería"
    },
    "002": {
        "nombre": "Luis",
        "edad": 22,
        "carrera": "Medicina"
    }
}

#Acceder a una clave
entrar = estudiantes.get('001',{}).get('nombre')
print(entrar)

#Modificar datos
estudiantes['001']['nombre']='Zacatito'
#Acceder a la informacion
print(estudiantes['001']['nombre'])

#Agregar nuevos elementos
estudiantes["003"] = {
    "nombre": "Carlos",
    "edad": 19,
    "carrera": "Derecho"
}

#Eliminar
del estudiantes['001']['edad']
#Acceder al cambio
print(estudiantes['001'])