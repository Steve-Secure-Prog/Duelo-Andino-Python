# Duelo Andino · Flujogramas
Lógica de Programación | Aprendizaje autónomo 2

Los extremos redondeados indican inicio o fin. Los rectángulos representan acciones, los rombos plantean decisiones y los paralelogramos muestran entradas o salidas. Las flechas indican qué paso sigue. Cada flujograma describe una parte del programa.

## 1. Preparación de la partida
```mermaid
flowchart TD
 A([Inicio]) --> B[Crear ventana y campo de 760 por 440]
 B --> C[Dibujar paletas, línea central y pelota]
 C --> D[Iniciar marcador en cero a cero]
 D --> P[Configurar franjas según flujo 7]
 P --> E[Conectar el teclado con mover]
 E --> F[Iniciar mover_pelota]
 F --> G[Atender eventos con mainloop]
 G --> H{¿Se cerró la ventana?}
 H -->|Sí| I([Fin del programa])
 H -->|No| J[Procesar tecla o actualización pendiente]
 J --> G
```

## 2. Movimiento de las paletas
La función mover responde a una pulsación. Cada paso mide como máximo 10 píxeles.
```mermaid
flowchart TD
 A([Inicio del evento]) --> B[/Leer tecla/]
 B --> C{¿Qué tecla se pulsó?}
 C -->|W o S| D[Seleccionar paleta turquesa]
 C -->|Flechas verticales| E[Seleccionar paleta naranja]
 C -->|Otra| Z([Fin del evento])
 D --> F{¿W o flecha arriba?}
 E --> F
 F -->|Sí| G[Medir espacio hasta el borde superior]
 F -->|No| H[Medir espacio hasta el borde inferior]
 G --> I{¿Queda espacio?}
 H --> I
 I -->|Sí| J[Avanzar en esa dirección sin superar el espacio libre]
 I -->|No| Z
 J --> Z
```

## 3. Movimiento y rebotes
En mover_pelota se revisa primero el eje vertical y después el horizontal. La posición anterior permite saber si la pelota acaba de cruzar la cara de la paleta.
```mermaid
flowchart TD
 A([Inicio de actualización activa]) --> B[Mover pelota y consultar coordenadas]
 B --> V[Calcular valor según flujo 8]
 V --> C{¿Toca techo o suelo?}
 C -->|Sí| D[Invertir velocidad vertical]
 C -->|No| E{¿Hacia dónde viaja?}
 D --> E
 E -->|Izquierda| F{¿Cruza de frente la paleta turquesa a su altura?}
 E -->|Derecha| G{¿Cruza de frente la paleta naranja a su altura?}
 F -->|Sí| H[Invertir velocidad horizontal]
 G -->|Sí| H
 F -->|No| I[Revisar marcador según flujo 4]
 G -->|No| I
 H --> I
 I --> J[Volver al flujo 5 para comprobar victoria]
 J --> K([Fin de actualización])
```

## 4. Marcador
```mermaid
flowchart TD
 A([Revisar posición]) --> B{¿Salió por la izquierda?}
 B -->|Sí| C[Sumar el valor calculado al jugador naranja]
 B -->|No| D{¿Salió por la derecha?}
 D -->|Sí| E[Sumar el valor calculado al jugador turquesa]
 D -->|No| Z([Volver al flujo 3])
 C --> F[/Mostrar el nuevo marcador/]
 E --> F
 F --> G[Centrar pelota e invertir dirección horizontal]
 G --> Z
```

## 5. Victoria, pausa y reinicio
La función mover_pelota comprueba el estado al inicio y la victoria después del flujo 4. El teclado puede cambiar el estado entre actualizaciones.
```mermaid
flowchart TD
 A([Inicio de actualización]) --> B{¿Estado de juego activo?}
 B -->|No| H[Programar siguiente revisión en 16 ms]
 B -->|Sí| C[Procesar movimiento, rebotes y puntos]
 C --> D{¿Alguien alcanzó 5 o más?}
 D -->|No| H
 D -->|Sí| E[Cambiar estado a fin]
 E --> F[/Mostrar ganador y opción R/]
 F --> H
 H --> I([Fin de actualización])
```

## 6. Controles de partida
```mermaid
flowchart TD
 A([Tecla recibida]) --> B{¿Es R?}
 B -->|Sí| C[Restablecer marcador, paletas, pelota y velocidades]
 C --> D[Activar juego y borrar aviso]
 B -->|No| E{¿Es Espacio?}
 E -->|Sí| F{¿Estado actual?}
 F -->|Juego| G[Pausar y mostrar aviso]
 F -->|Pausa| D
 F -->|Fin| Z([Fin del evento])
 E -->|No| H{¿Juego activo?}
 H -->|Sí| I[Aplicar controles del flujo 2]
 H -->|No| Z
 I --> Z
 D --> Z
 G --> Z
```

## 7. Dibujo de las franjas al iniciar
El valor de modo_dorado se configura en el código antes de ejecutar el juego.

```mermaid
flowchart TD
 A([Configurar campo]) --> B{¿Modo dorado activo?}
 B -->|No| Z([Continuar preparación])
 B -->|Sí| C[Preparar las posiciones 5 y 755]
 C --> D{¿Queda alguna posición?}
 D -->|Sí| E[Tomar la siguiente posición horizontal]
 E --> F[Dibujar franja desde la altura 170 hasta 270]
 F --> D
 D -->|No| Z
```

## 8. Valor de una posible anotación
El valor se calcula en cada movimiento. Solo se suma si la pelota sale por un lateral.

```mermaid
flowchart TD
 A([Leer posición]) --> B[Calcular la altura del centro de la pelota]
 B --> C[Asignar 1 punto por defecto]
 C --> D{¿Modo dorado activo?}
 D -->|Sí| E{¿Centro entre 170 y 270 inclusive?}
 D -->|No| Z([Continuar con los rebotes])
 E -->|Sí| F[Cambiar el valor a 2 puntos]
 E -->|No| Z
 F --> Z
```

## Resultado y aprendizaje
El jugador 1 ganó 6–4. La meta de cinco puntos funciona como un mínimo. Con cuatro puntos, una anotación doble lleva el marcador directamente a seis. La condición `>=` reconoce la victoria incluso si el jugador supera la meta.

Al principio, el cálculo del valor dependía de una colisión con la paleta derecha. Si la pelota pasaba de largo, el programa intentaba sumar una variable sin valor. Al asignar primero un punto en cada movimiento, todas las salidas tienen un valor definido.
