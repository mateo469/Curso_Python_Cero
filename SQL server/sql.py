#Aprenderemos a crear, modificar, seleccionar, eliminar, consultar usando python y sql server
import os
#Importar la libreria que permite conectar con el motor de base de datos de sql server
import pyodbc
# Limpiar consola
os.system('cls' if os.name == 'nt' else 'clear')

#Crear una nueva base de datos
"""nueva_base = 'Veterinaria'

conexion = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=LAPTOP-GVHSJR9D\SQLMONTIEL;"
    "DATABASE=master;"
    "UID=sa;"
    "PWD=12345"
)
conexion.autocommit=True
cursor = conexion.cursor()
#Intentar crear la base de datos

try:
    cursor.execute(f'Use {nueva_base}')
    print(f'La base de datos {nueva_base} ya existe')
except pyodbc.Error:
    #Sino existe crearla
    print(f'La base de datos {nueva_base} no existe crearla')
    try:
        cursor.execute(f'CREATE DATABASE {nueva_base}')
        print(f'La base de datos {nueva_base} fue creada con exito')
    except pyodbc.Error as e :
        print(f'Ocurrio un error al crear la base {e}')"""
#usar la base de datos
conexion = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=LAPTOP-GVHSJR9D\SQLMONTIEL;"
    "DATABASE=Veterinaria;"
    "UID=sa;"
    "PWD=12345"
)
#conexion.autocommit=True
cursor = conexion.cursor()

#Proceder a crear las tablas
# -------- 4. CREAR TABLAS --------
cursor.execute("""
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Dueños' AND xtype='U')
CREATE TABLE Dueños (
    id_dueño INT PRIMARY KEY IDENTITY(1,1),
    nombre NVARCHAR(100) NOT NULL,
    telefono NVARCHAR(20),
    direccion NVARCHAR(MAX)
)
""")

cursor.execute("""
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Mascotas' AND xtype='U')
CREATE TABLE Mascotas (
    id_mascota INT PRIMARY KEY IDENTITY(1,1),
    nombre NVARCHAR(50) NOT NULL,
    especie NVARCHAR(30),
    raza NVARCHAR(50),
    fecha_nacimiento DATE,
    id_dueño INT,
    FOREIGN KEY (id_dueño) REFERENCES Dueños(id_dueño)
)
""")

cursor.execute("""
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Veterinarios' AND xtype='U')
CREATE TABLE Veterinarios (
    id_veterinario INT PRIMARY KEY IDENTITY(1,1),
    nombre NVARCHAR(100) NOT NULL,
    especialidad NVARCHAR(50)
)
""")

cursor.execute("""
IF NOT EXISTS (SELECT * FROM sysobjects WHERE name='Citas' AND xtype='U')
CREATE TABLE Citas (
    id_cita INT PRIMARY KEY IDENTITY(1,1),
    fecha DATETIME NOT NULL,
    motivo NVARCHAR(MAX),
    id_mascota INT,
    id_veterinario INT,
    FOREIGN KEY (id_mascota) REFERENCES Mascotas(id_mascota),
    FOREIGN KEY (id_veterinario) REFERENCES Veterinarios(id_veterinario)
)
""")
conexion.commit()
conexion.close()
print('Tablas creadas correctamente')


