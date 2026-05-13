import tkinter as tk
import os
os.system('cls' if os.name== 'nt' else 'clear')
import math

root = tk.Tk()
root.title("Se busca novia")
root.geometry("800x800")
root.resizable(False, False)

canvas = tk.Canvas(root, width=800, height=800, highlightthickness=0)
canvas.pack()

# Fondo degradado
def draw_gradient():
    for i in range(256):
        color = f"#{i//3:02x}{i//4:02x}{i//2:02x}"
        canvas.create_rectangle(0, i*3, 800, (i+1)*3, fill=color, outline=color)

draw_gradient()

# Dibujar corazón simétrico
def draw_heart(scale=1.0, opacity=255):
    canvas.delete("heart")
    points = []
    for t in range(0, 360, 5):
        rad = math.radians(t)
        x = 16 * math.sin(rad)**3
        y = 13 * math.cos(rad) - 5 * math.cos(2*rad) - 2 * math.cos(3*rad) - math.cos(4*rad)
        points.append((400 + x*scale*15, 400 - y*scale*15))
    red_intensity = max(0, min(255, opacity))
    color = f"#{red_intensity:02x}0000"
    canvas.create_polygon(points, fill=color, outline="black", smooth=True, tags="heart")

# Animación del corazón con after()
opacity = 0
scale = 0.5

def animate_heart():
    global opacity, scale
    if opacity <= 255:
        draw_heart(scale, opacity)
        scale += 0.01
        opacity += 5
        root.after(50, animate_heart)
    else:
        animate_text()

# Animación del texto con efecto viento
angle = 0
def animate_text():
    global angle
    x_offset = 20 * math.sin(angle)
    y_offset = 5 * math.cos(angle/2)
    canvas.delete("text")
    canvas.create_text(
        400 + x_offset, 400 + y_offset,
        text="💛 Se busca novia 💛\n\nRequisitos:\n❤ Python\n❤ IA\n❤ Java\n❤ N8N\n❤ Rust\n\n💫 Y sobre todo que sea fiel 💫",
        font=("Segoe Script", 20, "bold"),
        fill="white",
        justify="center",
        tags="text"
    )
    angle += 0.1
    root.after(50, animate_text)

animate_heart()
root.mainloop()


