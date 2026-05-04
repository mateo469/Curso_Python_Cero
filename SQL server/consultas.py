import os
import pyodbc
os.system('cls')

#Importar la cadena de conexion
try:
    conexion = pyodbc.connect(
        "DRIVER={ODBC Driver 17 for SQL Server};"
        "SERVER=LAPTOP-GVHSJR9D\SQLMONTIEL;"
        "DATABASE=Veterinaria;"
        "UID=sa;"
        "PWD=12345"
    )
    cursor = conexion.cursor()
    print('Conexion existosa')

     # Opcional: probar la conexión con una consulta simple
    cursor.execute("SELECT @@VERSION")
    version = cursor.fetchone()
    print(f"📊 Conectado a: {version[0][:50]}...")

    #Realizar una consulta a una tabla de la base de datos creada
    query= 'Dueños'
    cursor.execute(f'SELECT * FROM {query}')
    for x in cursor.fetchall():
        print(x)

    #consultar la tabla
    cursor.execute("SELECT * FROM Dueños")

    columnas = [col[0] for col in cursor.description]

    for fila in cursor.fetchall():
       registro = dict(zip(columnas, fila))
       print(registro)

    #Total de mascotas por dueños
    cursor.execute("""
    SELECT d.nombre, COUNT(m.id_mascota) AS total
    FROM Dueños d
    LEFT JOIN Mascotas m ON d.id_dueño = m.id_dueño
    GROUP BY d.nombre
    """)

    for nombre, total in cursor.fetchall():
       print(f"{nombre}: {total} mascotas")

except pyodbc.Error as e:
    print(f'Ocurrio un error en l conexion {e}')
finally:
    #Cerrar cursor y conexion
    if 'cursor' in locals():
        cursor.close()
    if 'conexion' in locals():
        conexion.close()
        print('🔐 conexion cerrada')

#Realizar consultas sql