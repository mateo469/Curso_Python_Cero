import tkinter as tk
import random

opciones = ["piedra", "papel", "tijera"]

# Lógica del juego
def determinar_ganador(usuario, computadora):
    if usuario == computadora:
        return "Empate"
    elif (usuario == "piedra" and computadora == "tijera") or \
         (usuario == "tijera" and computadora == "papel") or \
         (usuario == "papel" and computadora == "piedra"):
        return "Ganaste"
    else:
        return "Perdiste"

# Función al presionar botón
def jugar(eleccion_usuario):
    eleccion_pc = random.choice(opciones)
    resultado = determinar_ganador(eleccion_usuario, eleccion_pc)
    
    label_usuario.config(text=f"Tú elegiste: {eleccion_usuario}")
    label_pc.config(text=f"Computadora eligió: {eleccion_pc}")
    label_resultado.config(text=resultado)

# Ventana principal
ventana = tk.Tk()
ventana.title("Piedra, Papel o Tijera")
ventana.geometry("400x300")

# Etiquetas
label_titulo = tk.Label(ventana, text="Elige una opción", font=("Arial", 16))
label_titulo.pack(pady=10)

label_usuario = tk.Label(ventana, text="Tú elegiste: ", font=("Arial", 12))
label_usuario.pack()

label_pc = tk.Label(ventana, text="Computadora eligió: ", font=("Arial", 12))
label_pc.pack()

label_resultado = tk.Label(ventana, text="", font=("Arial", 14, "bold"))
label_resultado.pack(pady=10)

# Botones
frame_botones = tk.Frame(ventana)
frame_botones.pack(pady=20)

btn_piedra = tk.Button(frame_botones, text="Piedra", width=10, command=lambda: jugar("piedra"))
btn_piedra.grid(row=0, column=0, padx=5)

btn_papel = tk.Button(frame_botones, text="Papel", width=10, command=lambda: jugar("papel"))
btn_papel.grid(row=0, column=1, padx=5)

btn_tijera = tk.Button(frame_botones, text="Tijera", width=10, command=lambda: jugar("tijera"))
btn_tijera.grid(row=0, column=2, padx=5)

# Ejecutar aplicación
ventana.mainloop()
