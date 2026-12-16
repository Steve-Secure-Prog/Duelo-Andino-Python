# Duelo Andino

**Proyecto integrador de Lógica de Programación · UIDE · 15 de diciembre de 2026**

Walter Steve Carrión Guerra · Ingeniería en Ciberseguridad · Trabajo individual

El objetivo es usar funciones, condiciones y ciclos para simular una partida entre dos jugadores.

[Informe PDF](Informe_UIDE.pdf) · [Word](Informe_UIDE.docx) · [Presentación](Exposicion_UIDE.pptx) · [Video](Demo.avi) · [Casos de uso](Casos.png) · [Arquitectura](Arquitectura.png)

## Unidad 4 y verificación

Descarga el repositorio completo. Mantén [mejora.py](mejora.py) junto a juego.py. El juego usa la función pura premio para calcular los puntos sin cambiar el marcador. Ejecuta `python mejora.py` para aplicar la función a cuatro alturas con map y `python pruebas.py` para repetir nueve comprobaciones. El video con entradas simuladas termina 0–5. La prueba automática del 6–4 parte de un empate preparado.

## Aprendizaje autónomo 2

Duelo Andino es un juego de paletas para dos personas que comparten un teclado. Gana quien alcanza cinco puntos o más. En una prueba con empate preparado el marcador terminó **6–4**. Ese resultado explica una de las decisiones más importantes del programa: una jugada puede valer dos puntos.

[Primer avance](avance.py) · [Juego completo](juego.py) · [Ocho flujogramas](Flujogramas_Duelo_Andino.md)

## Cómo jugar

Con Python 3 y Tkinter disponibles, abre la terminal en la carpeta del proyecto y ejecuta:

```bash
python juego.py
```

Para probar la primera versión, cierra la ventana del juego y ejecuta `python avance.py`.

| Teclas | Acción |
|---|---|
| W y S | Subir y bajar la paleta turquesa |
| Flechas arriba y abajo | Mover la paleta naranja |
| Espacio | Pausar o continuar |
| R | Reiniciar los puntos y las posiciones |

Si la pelota sale por la derecha, anota el jugador turquesa. Si sale por la izquierda, anota el naranja. La salida vale un punto, o dos si el centro de la pelota queda a la altura de la franja dorada.

## Paso 1 · Qué quería resolver

Mi objetivo fue convertir las reglas del juego en instrucciones que pudiera comprobar por separado. Primero necesitaba dibujar las paletas y moverlas sin que salieran del campo. Después debía distinguir un rebote de una anotación y decidir cuándo terminar la partida.

Empecé con un campo de 760 por 440 píxeles. Al pulsar W, la paleta sube porque disminuye su coordenada vertical. Si le faltan cinco píxeles para llegar al borde y el movimiento normal es de diez, solo debe avanzar cinco. La función `min` permite elegir la distancia más corta.

### Elección de herramientas

Trabajé con Python y Visual Studio Code. Para elegir cómo mover la pelota consideré dos enfoques. La [documentación de Tkinter](https://docs.python.org/es/3/library/tkinter.html#threading-model) explica cómo una ventana procesa eventos. Eso me permitió separar la respuesta al teclado del movimiento automático. La [documentación de Pygame](https://www.pygame.org/docs/ref/time.html#pygame.time.Clock.tick) presenta un reloj que permite medir cuánto tiempo pasa entre actualizaciones.

Elegí Tkinter porque ya podía dibujar las paletas y leer el teclado en la misma ventana. Con `after(16, mover_pelota)` solicito otra actualización después de 16 milisegundos. Si el equipo tarda más en procesarla, la pelota puede avanzar más despacio. Para mantener una velocidad más uniforme tendría que medir el tiempo real entre movimientos.

## Paso 2 · Cómo organicé el programa

| Parte | Responsabilidad | Ejemplo |
|---|---|---|
| Entrada | Leer el teclado con `mover(event)` | Espacio cambia entre jugando y pausado |
| Reglas | Actualizar la partida con `mover_pelota()` | Detectar rebotes, sumar puntos y comprobar la victoria |
| Presentación | Dibujar en el lienzo de Tkinter | Actualizar el marcador con `itemconfig` |

El bucle `for` recorre las posiciones 5 y 755 para dibujar las dos franjas sin repetir las instrucciones. Las condiciones `if` y `elif` permiten decidir a quién corresponde cada punto.

### Dos posibles reglas

Con `modo_dorado = False` cada salida vale un punto. Es fácil anticipar cuánto falta para ganar. Con `True`, una salida central puede cambiar el resultado más rápido. Dejé esta opción en el código para comparar las reglas antes de ejecutar el programa. La franja comprende las alturas de 170 a 270, incluidos los extremos.

```mermaid
flowchart TD
 A([Salida lateral]) --> B{¿Modo dorado activo?}
 B -->|Sí| C{¿Centro entre 170 y 270?}
 B -->|No| D[Sumar un punto]
 C -->|No| D
 C -->|Sí| E[Sumar dos puntos]
 D --> F[/Actualizar marcador/]
 E --> F
 F --> G{¿Alguien tiene 5 o más?}
 G -->|Sí| H[/Mostrar ganador/]
 H --> I([Fin de partida])
 G -->|No| J([Continuar desde el centro])
```

## Pruebas y correcciones

| Situación | Qué observé | Qué aprendí |
|---|---|---|
| Mover la primera paleta | Quedaba otro rectángulo en el centro | Cada llamada a `create_rectangle` crea una figura. Eliminé la llamada duplicada. |
| Anotar sin tocar antes la paleta derecha | Apareció `UnboundLocalError` | El cálculo estaba dentro de una condición. Ahora asigno primero el valor 1 y lo cambio a 2 cuando corresponde. |
| Pausar con 2–2 | Se mostró el aviso de pausa y se conservó el marcador | Separar el estado de los puntos permite continuar la partida. |
| Terminar con 6–4 | Apareció el mensaje de victoria del jugador 1 | Desde 4, una anotación doble supera la meta. La comparación correcta es `>= 5`. |
| Pulsar R | La partida volvió a empezar | Reiniciar requiere recuperar las posiciones y el marcador inicial. |

## Conclusión

El problema que más me ayudó a entender los condicionales fue el de la puntuación. Una pelota puede salir sin tocar la paleta. Por eso el cálculo del punto debe funcionar incluso cuando no hay colisión. El resultado 6–4 también me enseñó a probar qué pasa cuando un contador supera el límite.

Queda abierta una pregunta: ¿la zona dorada cambia la forma de defender? Para comprobarlo jugaría varias partidas con las mismas personas, alternaría las dos reglas y compararía cuántas veces la pelota sale por el centro.


