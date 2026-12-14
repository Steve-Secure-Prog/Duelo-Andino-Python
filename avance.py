import tkinter as tk
print("Bienvenido a Duelo Andino")
ventana = tk.Tk() #Crear la ventana principal
ventana.title("Duelo Andino") #Coloca el titutlo de la ventana
ventana.geometry("760x440") #Dimensiones de la ventana
ventana.configure(bg="#102039")  # Color de fondo de la ventana
campo = tk.Canvas(ventana, width=760, height=440, bg="#102039", highlightthickness=0) #Crear el campo de juego
campo.pack()
jugador1 = campo.create_rectangle(30, 175, 44, 265, fill="turquoise") # Crear la paleta del jugador 1
jugador2 = campo.create_rectangle(716, 175, 730, 265, fill="orange") # Crear la paleta del jugador 2
campo.create_line(380, 0, 380, 440, fill="white", dash=(10, 10)) # Crear la linea central
def mover(event):
    tecla = event.keysym.lower() # Obtener la tecla presionada y convertirla a minúscula
    posicion1 = campo.coords(jugador1) # Obtener la posición actual de la paleta del jugador 1
    posicion2 = campo.coords(jugador2) # Obtener la posición actual de la paleta del jugador 2
    if tecla == "w" and posicion1[1] > 0:
        campo.move(jugador1, 0, -min(10, posicion1[1])) # Mover la paleta del jugador 1 hacia arriba
    elif tecla == "s" and posicion1[3] < 440:
        campo.move(jugador1, 0, min(10, 440 - posicion1[3])) #  Mover la paleta del jugador 1 hacia abajo
    elif tecla == "up" and posicion2[1] > 0:
        campo.move(jugador2, 0, -min(10, 400 - posicion2[1])) # Mover la paleta del jugador 2 hacia arriba
    elif tecla == "down" and posicion2[3] < 440:
        campo.move(jugador2, 0, min(10, 440 - posicion2[3])) # Mover la paleta del jugador 2 hacia abajo
ventana.bind("<KeyPress>", mover) # Detectar las teclas presionadas
ventana.mainloop() #Mantener la ventana abierta