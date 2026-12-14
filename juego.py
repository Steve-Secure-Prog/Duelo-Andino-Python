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
pelota = campo.create_oval(370, 210, 390, 230, fill="white") # Crear la pelota
velocidad_x = 4 # Velocidad de la pelota en el eje x
velocidad_y = 3 # Velocidad de la pelota en el eje y
puntos1 = 0 # Puntos del jugador 1 # Puntuacion incial de los jugadores
puntos2 = 0 # Puntos del jugador 2}
puntos_maximos = 5 # Puntos maximos para ganar
estado = "jugando" # Estado del juego
zona_inicio = 170
zona_final = 270
modo_dorado = True
if modo_dorado:
    for x in[5, 755]:
        campo.create_line(x, zona_inicio, x, zona_final,fill="gold", width=6) # Crear las zonas de puntuacion doble
marcador1 = campo.create_text(290, 40, text=puntos1, fill="turquoise", font=("Arial", 30, "bold")) # Marcador del jugador 1
marcador2 = campo.create_text(470, 40, text=puntos2, fill="orange", font=("Arial", 30, "bold")) # Marcador del jugador 2
mensaje = campo.create_text(380, 160, text="", fill="white", font=("Arial", 22, "bold"), justify="center") # Mensaje de victoria y pausa
def mover(event):
    global puntos1, puntos2, estado
    global velocidad_x, velocidad_y
    tecla = event.keysym.lower() # Obtener la tecla presionada
    if tecla == "r": # Reiniciar el juego si se presiona 'R' y el juego ha terminado
        puntos1 = 0
        puntos2 = 0
        estado = "jugando" # Cambiar el estado del juego a jugando
        velocidad_x = 4 # Reiniciar la velocidad de la pelota en el eje x
        velocidad_y = 3 # Reiniciar la velocidad de la pelota en el eje y
        campo.itemconfig(marcador1, text=puntos1) # Actualizar marcador del jugador 1
        campo.itemconfig(marcador2, text=puntos2) # Actualizar marcador del jugador 2
        campo.itemconfig(mensaje, text="") # Limpiar el mensaje de victoria
        
        campo.coords(pelota, 370, 210, 390, 230) # Reiniciar la posición de la pelota
        campo.coords(jugador1, 30, 175, 44, 265) # Reiniciar la posición de la paleta del jugador 1
        campo.coords(jugador2, 716, 175, 730, 265) # Reiniciar la posición de la paleta del jugador 2
        return
    if tecla == "space": # Pausar el juego si se presiona 'Espacio'
        if estado == "jugando":
            estado = "pausado" # Cambiar el estado del juego a pausado
            campo.itemconfig(mensaje, text="Juego pausado\nPresiona 'Espacio' para continuar", fill="white") # Mostrar mensaje de pausa
        elif estado == "pausado":
            estado = "jugando" # Cambiar el estado del juego a jugando
            campo.itemconfig(mensaje, text="") # Limpiar el mensaje de pausa
        return
    if estado != "jugando": # Si el juego no está en estado de juego, no mover las paletas
        return
    posicion1 = campo.coords(jugador1) # Obtener la posición actual de la paleta del jugador 1
    posicion2 = campo.coords(jugador2) # Obtener la posición actual de la paleta del jugador 2
    if tecla == "w" and posicion1[1] > 0:
        campo.move(jugador1, 0, -min(10, posicion1[1])) # Mover la paleta del jugador 1 hacia arriba
    elif tecla == "s" and posicion1[3] < 440:
        campo.move(jugador1, 0, min(10, 440 - posicion1[3])) #  Mover la paleta del jugador 1 hacia abajo
    elif tecla == "up" and posicion2[1] > 0:
        campo.move(jugador2, 0, -min(10, posicion2[1])) # Mover la paleta del jugador 2 hacia arriba
    elif tecla == "down" and posicion2[3] < 440:
        campo.move(jugador2, 0, min(10, 440 - posicion2[3])) # Mover la paleta del jugador 2 hacia abajo
ventana.bind("<KeyPress>", mover) # Detectar las teclas presionadas
def mover_pelota():
    global velocidad_x, velocidad_y
    global puntos1, puntos2, estado
    if estado != "jugando": # Si el juego no está en estado de juego, no mover la pelota
        ventana.after(16, mover_pelota) # Repetir el movimiento
        return
    campo.move(pelota, velocidad_x, velocidad_y) # Mover la pelota
    posicion_pelota = campo.coords(pelota) # Obtener la posición actual de la pelota
    posicion1 = campo.coords(jugador1) 
    posicion2 = campo.coords(jugador2)  
    centro_y = (posicion_pelota[1] + posicion_pelota[3]) / 2 # Calcular el centro de la pelota en el eje y
    valor_punto = 1 # Determinar el valor del punto
    if modo_dorado and zona_inicio <= centro_y <= zona_final: # Verificar si la pelota está en la zona dorada
        valor_punto = 2 # Determinar el valor del punto si la pelota está en la zona dorada
    if posicion_pelota[1] <= 0 or posicion_pelota[3] >= 440: # Rebote superior e inferior
        velocidad_y = -velocidad_y # Cambiar la dirección de la pelota en el eje y
    if (velocidad_x < 0 and
        posicion_pelota[0] <= posicion1[2] and
        posicion_pelota[0] - velocidad_x >= posicion1[2] and
        posicion_pelota[3] >= posicion1[1] and
        posicion_pelota[1] <= posicion1[3]): # Colision con el jugador 1
        velocidad_x = -velocidad_x # Cambiar la dirección de la pelota en el eje x
    if (velocidad_x > 0 and
        posicion_pelota[2] >= posicion2[0] and
        posicion_pelota[2] - velocidad_x <= posicion2[0] and
        posicion_pelota[3] >= posicion2[1] and
        posicion_pelota[1] <= posicion2[3]): # Colision con el jugador 2
        velocidad_x = -velocidad_x # Cambiar la dirección de la pelota en el eje x
    if posicion_pelota[2] <= 0: # Punto para el jugador 2
        puntos2 += valor_punto
        campo.itemconfig(marcador2, text=puntos2) # Actualizar marcador del jugador 2
        campo.coords(pelota, 370, 210, 390, 230) # Reiniciar la posición de la pelota
        velocidad_x = -velocidad_x # Cambiar la dirección de la pelota hacia el jugador 1
    elif posicion_pelota[0] > 760: # Punto para el jugador 1
        puntos1 += valor_punto
        campo.itemconfig(marcador1, text=puntos1) # Actualizar marcador del jugador 1
        campo.coords(pelota, 370, 210, 390, 230) # Reiniciar la posición de la pelota
        velocidad_x = -velocidad_x # Cambiar la dirección de la pelota hacia el jugador 2
    if puntos1 >= puntos_maximos: # Verificar si el jugador 1 ha ganado
        estado = "fin" # Cambiar el estado del juego a fin
        campo.itemconfig(mensaje, text="¡Jugador 1 gana!\nPresiona 'R' para reiniciar", fill="turquoise") # Mostrar mensaje de victoria del jugador 1
    elif puntos2 >= puntos_maximos: # Verificar si el jugador 2 ha ganado
        estado = "fin" # Cambiar el estado del juego a fin
        campo.itemconfig(mensaje, text="¡Jugador 2 gana!\nPresiona 'R' para reiniciar", fill="orange") # Mostrar mensaje de victoria del jugador 2
    ventana.after(16, mover_pelota) # Repetir el movimiento
mover_pelota()  # Iniciar el movimiento de la pelota
ventana.mainloop() #Mantener la ventana abierta