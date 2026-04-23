import os
import tkinter as tk
#Thinker desde cero
 #Crear mi ventana principal{}
ventana = tk.Tk()
ventana.title('Primer ventana')
ventana.geometry("300x200")

# Etiqueta
etiqueta = tk.Label(ventana, text="¡Hola, Tkinter!", background='red')
etiqueta.pack()


ventana.mainloop()
