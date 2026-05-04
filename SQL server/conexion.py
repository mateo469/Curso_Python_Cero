#Aprenderemos a crear, modificar, seleccionar, eliminar, consultar usando python y sql server
import os
os.system('cls')

#Importar la libreria que permite conectar con el motor de base de datos de sql server
import pyodbc

# Probar conexión a SQL Server
try:
    # Prueba de conexión (ajusta los valores)
    conn_str = (
        'DRIVER={ODBC Driver 17 for SQL Server};'
        'SERVER=LAPTOP-GVHSJR9D\SQLMONTIEL;'
        'Trusted_Connection=yes;'
    )
    
    conn = pyodbc.connect(conn_str)
    print("✅ Conexión exitosa a SQL Server")
    conn.close()
except Exception as e:
    print(f"⚠️ Error de conexión (esto es normal si no hay SQL Server local): {e}")