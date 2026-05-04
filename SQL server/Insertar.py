#Insertar 15 registros a la base creada
import os
import pyodbc
import random
from datetime import datetime, timedelta
os.system('cls' if os.name== 'nt' else 'clear')

#Realizar la conexion a mi motor de base de datos de sql server 2014
conexion = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=LAPTOP-GVHSJR9D\SQLMONTIEL;"
    "DATABASE=Veterinaria;"
    "UID=sa;"
    "PWD=12345"
)
cursor = conexion.cursor()
print('Conexion exitosa')

#Insertar informacion
# -------- DATOS REALISTAS --------

dueños = [
    ("Carlos Méndez", "555-1023", "Av. Reforma 123, CDMX"),
    ("Laura González", "555-2045", "Calle Hidalgo 45, Guadalajara"),
    ("Jorge Ramírez", "555-3098", "Col. Centro 89, Monterrey"),
    ("Ana Torres", "555-4123", "Av. Insurgentes Sur 456, CDMX"),
    ("Luis Herrera", "555-5234", "Calle Juárez 234, Puebla"),
    ("María López", "555-6345", "Col. Roma Norte 567, CDMX"),
    ("Pedro Castillo", "555-7456", "Av. Universidad 678, CDMX"),
    ("Sofía Vargas", "555-8567", "Calle Morelos 890, Querétaro"),
    ("Ricardo Díaz", "555-9678", "Col. Americana 123, Guadalajara"),
    ("Valeria Cruz", "555-1112", "Av. Patria 456, Zapopan"),
    ("Fernando Ríos", "555-2223", "Calle Allende 789, León"),
    ("Daniela Morales", "555-3334", "Col. Centro 321, Toluca"),
    ("Héctor Salinas", "555-4445", "Av. Tecnológico 654, Monterrey"),
    ("Patricia Navarro", "555-5556", "Calle Independencia 987, Mérida"),
    ("Andrés Ortega", "555-6667", "Col. Del Valle 111, CDMX")
]

veterinarios = [
    ("Dr. Juan Pérez", "Medicina General"),
    ("Dra. Karla Sánchez", "Cirugía"),
    ("Dr. Miguel Torres", "Dermatología"),
    ("Dra. Elena Ruiz", "Cardiología"),
    ("Dr. Roberto Vega", "Animales exóticos"),
    ("Dra. Lucía Campos", "Odontología veterinaria"),
    ("Dr. Sergio Luna", "Traumatología"),
    ("Dra. Patricia Flores", "Medicina interna"),
    ("Dr. Eduardo Castillo", "Neurología"),
    ("Dra. Gabriela Ortiz", "Oncología"),
    ("Dr. Raúl Mendoza", "Rehabilitación"),
    ("Dra. Alicia Paredes", "Oftalmología"),
    ("Dr. Tomás Herrera", "Cirugía"),
    ("Dra. Verónica Gil", "Dermatología"),
    ("Dr. Alberto Núñez", "Medicina general")
]

mascotas = [
    ("Max", "Perro", "Labrador Retriever"),
    ("Luna", "Gato", "Persa"),
    ("Rocky", "Perro", "Bulldog Inglés"),
    ("Milo", "Gato", "Siamés"),
    ("Toby", "Perro", "Golden Retriever"),
    ("Simba", "Gato", "Maine Coon"),
    ("Coco", "Ave", "Periquito Australiano"),
    ("Nala", "Gato", "Bengalí"),
    ("Bruno", "Perro", "Pastor Alemán"),
    ("Kiara", "Gato", "Esfinge"),
    ("Thor", "Perro", "Rottweiler"),
    ("Daisy", "Conejo", "Holland Lop"),
    ("Zeus", "Perro", "Doberman"),
    ("Mía", "Gato", "British Shorthair"),
    ("Bobby", "Perro", "Chihuahua")
]

motivos = [
    "Vacunación anual",
    "Chequeo general",
    "Problemas digestivos",
    "Revisión dermatológica",
    "Control postoperatorio",
    "Dolor articular",
    "Limpieza dental",
    "Consulta por alergia",
    "Seguimiento cardíaco",
    "Revisión ocular"
]
#Agrega esto ANTES de insertar datos
cursor.execute("DELETE FROM Citas")
cursor.execute("DELETE FROM Mascotas")
cursor.execute("DELETE FROM Veterinarios")
cursor.execute("DELETE FROM Dueños")

# Reiniciar IDENTITY (CLAVE)
cursor.execute("DBCC CHECKIDENT ('Dueños', RESEED, 0)")
cursor.execute("DBCC CHECKIDENT ('Mascotas', RESEED, 0)")
cursor.execute("DBCC CHECKIDENT ('Veterinarios', RESEED, 0)")
cursor.execute("DBCC CHECKIDENT ('Citas', RESEED, 0)")
#Procedemos a realizar la insercion
#Dueños
for d in dueños: 
    cursor.execute('INSERT INTO Dueños (nombre, telefono, direccion) VALUES (?, ?, ?)', d)

# -------- INSERTAR VETERINARIOS --------
for v in veterinarios:
    cursor.execute("INSERT INTO Veterinarios (nombre, especialidad) VALUES (?, ?)", v)

#------------Insertar registros de la mascotas
for i, m in enumerate(mascotas):
    fecha = datetime(2018, 1, 1) + timedelta(days=random.randint(0, 2000))
    id_dueño = (i % 15) + 1
    cursor.execute("""
    INSERT INTO Mascotas (nombre, especie, raza, fecha_nacimiento, id_dueño)
    VALUES (?, ?, ?, ?, ?)
    """, m[0], m[1], m[2], fecha, id_dueño)

# -------- INSERTAR CITAS --------
for i in range(15):
    fecha_cita = datetime.now() + timedelta(days=random.randint(1, 30))
    motivo = random.choice(motivos)
    id_mascota = (i % 15) + 1
    id_veterinario = random.randint(1, 15)

    cursor.execute("""
    INSERT INTO Citas (fecha, motivo, id_mascota, id_veterinario)
    VALUES (?, ?, ?, ?)
    """, fecha_cita, motivo, id_mascota, id_veterinario)

conexion.commit()
conexion.close()

print("Datos realistas insertados correctamente")
