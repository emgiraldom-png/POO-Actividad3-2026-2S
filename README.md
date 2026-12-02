# Universidad Nacional de Colombia - Sede Medellín

## Programación Orientada a Objetos 2026-2S

### Actividad 3 (individual, 10%)

- **Estudiante:** Emmanuel Giraldo Monsalve
- **Docente:** Walter Hugo Arboleda Mazo

Ejercicios 8.2 y 8.3 del libro *Ejercicios de programación orientada a objetos con Java y UML* (Leonardo Bermón Angarita), resueltos en Python con interfaz gráfica Tkinter e incluyendo la parte propuesta.

| Archivo | Ejercicio | Clases |
|---|---|---|
| `ejercicio_8_2_notas.py` | Ejercicio 8.2 — Componentes gráficos: notas (pág. 483) | `VentanaNotas`, `Notas` |
| `ejercicio_8_3_figuras.py` | Ejercicio 8.3 — Gestión de eventos: figuras (pág. 495) | `FiguraGeometrica`, `Cilindro`, `Esfera`, `Piramide`, `Cubo`, `Prisma`, `VentanaPrincipal`, `VentanaFigura` |

## Cómo ejecutar

```bash
python ejercicio_8_2_notas.py
python ejercicio_8_3_figuras.py
```

## Interfaz de usuario

![Ventana inicial](capturas/8_2_vacia.png)
![Resultados calculados](capturas/8_2_resultado.png)
![Ventana principal](capturas/8_3_principal.png)
![Cilindro](capturas/8_3_cilindro.png)

## Diagramas

### Ejercicio 8.2 — Componentes gráficos: notas (pág. 483)

**Diagrama de clases**

```mermaid
classDiagram
    class VentanaNotas {
        - raiz: Tk
        - campo_estudiante: Entry
        - campos_notas: list[Entry]
        - etiquetas: dict[str, Label]
        +VentanaNotas(raiz: Tk)
        + leer_notas(): list | None
        + calcular(): None
        + limpiar(): None
    }
    class Notas {
        + NOTA_MINIMA: float = 0.0
        + NOTA_MAXIMA: float = 5.0
        + NOTA_APROBATORIA: float = 3.0
        + estudiante: str
        + notas: list[float]
        +Notas(estudiante, notas)
        + calcular_promedio(): float
        + calcular_desviacion(): float
        + calcular_mayor(): float
        + calcular_menor(): float
        + estado(): str
    }
    VentanaNotas --> Notas : crea  1
```

![Diagrama de objetos](diagramas/objetos_ejercicio_8_2_notas.png)

![Casos de uso](diagramas/casos_uso_ejercicio_8_2_notas.png)

### Ejercicio 8.3 — Gestión de eventos: figuras (pág. 495)

**Diagrama de clases**

```mermaid
classDiagram
    class FiguraGeometrica {
        # volumen: float
        # superficie: float
        + get_volumen(): float
        + get_superficie(): float
        + calcular_volumen(): float
        + calcular_superficie(): float
        + actualizar(): None
    }
    class Cilindro {
        - radio: float
        - altura: float
        + calcular_volumen()
        + calcular_superficie()
    }
    class Esfera {
        - radio: float
        + calcular_volumen()
        + calcular_superficie()
    }
    class Piramide {
        - base: float
        - altura: float
        - apotema: float
        + calcular_volumen()
        + calcular_superficie()
    }
    class Cubo {
        - arista: float
        + calcular_volumen()
        + calcular_superficie()
    }
    class Prisma {
        - largo: float
        - ancho: float
        - altura: float
        + calcular_volumen()
        + calcular_superficie()
    }
    class VentanaPrincipal {
        + FIGURAS: dict
        - raiz: Tk
        + abrir(nombre: str): VentanaFigura
    }
    class VentanaFigura {
        - clase_figura: type
        - entradas: list[Entry]
        - volumen: Label
        - superficie: Label
        +VentanaFigura(padre, nombre, campos, clase_figura)
        + calcular(): None
    }
    FiguraGeometrica <|-- Cilindro
    FiguraGeometrica <|-- Esfera
    FiguraGeometrica <|-- Piramide
    FiguraGeometrica <|-- Cubo
    FiguraGeometrica <|-- Prisma
    VentanaPrincipal --> VentanaFigura : abre
    VentanaFigura ..> FiguraGeometrica : crea
```

![Diagrama de objetos](diagramas/objetos_ejercicio_8_3_figuras.png)

![Casos de uso](diagramas/casos_uso_ejercicio_8_3_figuras.png)

