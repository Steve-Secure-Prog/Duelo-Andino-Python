from unittest.mock import patch
from types import SimpleNamespace
import tkinter as tk

# El reloj queda bajo control de la prueba para avanzar un paso a la vez.
with patch.object(tk.Tk, "mainloop"), patch.object(tk.Tk, "after"):
    import juego as j
    c = j.campo

    def tecla(t):
        j.mover(SimpleNamespace(keysym=t))

    def salida(y):
        j.velocidad_x, j.velocidad_y = 4, 3
        c.coords(j.pelota, 759, y-13, 779, y+7)
        j.mover_pelota()

    for y, esperado in [(169,1),(170,2),(270,2),(271,1)]:
        tecla("r")
        salida(y)
        assert j.puntos1 == esperado
    tecla("r")
    for _ in range(25):
        tecla("w")
    assert c.coords(j.jugador1)[1] == 0
    tecla("space")
    antes = c.coords(j.pelota)
    j.mover_pelota()
    assert c.coords(j.pelota) == antes
    tecla("r")
    c.coords(j.pelota,693,210,713,230)
    j.mover_pelota()
    assert j.velocidad_x == -4
    j.puntos1 = j.puntos2 = 4
    salida(170)
    assert (j.puntos1,j.puntos2,j.estado) == (6,4,"fin")
    tecla("r")
    assert (j.puntos1,j.puntos2,j.estado) == (0,0,"jugando")
    print("9 comprobaciones correctas")
    j.ventana.destroy()
