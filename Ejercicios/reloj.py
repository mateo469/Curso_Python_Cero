import tkinter as tk
from datetime import datetime

# Crear ventana
ventana = tk.Tk()
ventana.title("Reloj Digital")
ventana.geometry("400x200")
ventana.configure(bg="#1e1e1e")

# Función para actualizar la hora
def actualizar_reloj():
    tiempo_actual = datetime.now().strftime("%H:%M:%S")
    etiqueta_hora.config(text=tiempo_actual)
    ventana.after(1000, actualizar_reloj)  # actualizar cada segundo

# Etiqueta del reloj
etiqueta_hora = tk.Label(
    ventana,
    font=("Helvetica", 40, "bold"),
    bg="#1e1e1e",
    fg="#00ffcc"
)
etiqueta_hora.pack(expand=True)

# Etiqueta de fecha
etiqueta_fecha = tk.Label(
    ventana,
    font=("Helvetica", 14),
    bg="#1e1e1e",
    fg="#ffffff"
)
etiqueta_fecha.pack()

# Función para actualizar la fecha
def actualizar_fecha():
    fecha_actual = datetime.now().strftime("%A, %d %B %Y")
    etiqueta_fecha.config(text=fecha_actual)
    ventana.after(60000, actualizar_fecha)  # actualizar cada minuto

# Iniciar actualizaciones
actualizar_reloj()
actualizar_fecha()

# Ejecutar aplicación
ventana.mainloop()
