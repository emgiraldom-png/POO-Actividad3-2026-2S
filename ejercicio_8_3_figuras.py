"""
Ejercicio 8.3 - Gestión de eventos (Bermón, pág. 495)
Programa con interfaz gráfica que calcula el volumen y la superficie de un
cilindro, una esfera y una pirámide, usando una jerarquía de clases.

Ejercicio propuesto (pág. 517):
- Agregar el cálculo del volumen y la superficie del cubo y del prisma.
- Mostrar en cada ventana la imagen de la figura geométrica correspondiente.

Autor: Emmanuel Giraldo Monsalve
"""
import math
import tkinter as tk
from tkinter import messagebox


# ------------------------------------------------------------------ modelo
class FiguraGeometrica:
    """Clase padre: toda figura tiene volumen y superficie."""

    def __init__(self):
        self.volumen = 0.0
        self.superficie = 0.0

    def get_volumen(self) -> float:
        return self.volumen

    def get_superficie(self) -> float:
        return self.superficie

    def calcular_volumen(self) -> float:
        raise NotImplementedError

    def calcular_superficie(self) -> float:
        raise NotImplementedError

    def actualizar(self):
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()


class Cilindro(FiguraGeometrica):
    def __init__(self, radio: float, altura: float):
        super().__init__()
        self.radio = radio
        self.altura = altura
        self.actualizar()

    def calcular_volumen(self):
        return math.pi * self.altura * self.radio ** 2

    def calcular_superficie(self):
        return 2 * math.pi * self.radio * self.altura + 2 * math.pi * self.radio ** 2


class Esfera(FiguraGeometrica):
    def __init__(self, radio: float):
        super().__init__()
        self.radio = radio
        self.actualizar()

    def calcular_volumen(self):
        return 4 / 3 * math.pi * self.radio ** 3

    def calcular_superficie(self):
        return 4 * math.pi * self.radio ** 2


class Piramide(FiguraGeometrica):
    """Pirámide de base cuadrada."""

    def __init__(self, base: float, altura: float, apotema: float):
        super().__init__()
        self.base = base
        self.altura = altura
        self.apotema = apotema
        self.actualizar()

    def calcular_volumen(self):
        return self.base ** 2 * self.altura / 3

    def calcular_superficie(self):
        return self.base ** 2 + 2 * self.base * self.apotema


# ---- Figuras nuevas (ejercicio propuesto) ----
class Cubo(FiguraGeometrica):
    def __init__(self, arista: float):
        super().__init__()
        self.arista = arista
        self.actualizar()

    def calcular_volumen(self):
        return self.arista ** 3

    def calcular_superficie(self):
        return 6 * self.arista ** 2


class Prisma(FiguraGeometrica):
    """Prisma rectangular (largo x ancho x altura)."""

    def __init__(self, largo: float, ancho: float, altura: float):
        super().__init__()
        self.largo = largo
        self.ancho = ancho
        self.altura = altura
        self.actualizar()

    def calcular_volumen(self):
        return self.largo * self.ancho * self.altura

    def calcular_superficie(self):
        return 2 * (self.largo * self.ancho + self.largo * self.altura + self.ancho * self.altura)


# ------------------------------------------------------------------ dibujos (ejercicio propuesto)
def dibujar_figura(canvas: tk.Canvas, nombre: str):
    c, azul, borde = canvas, "#9cc3e6", "#1f3b63"
    if nombre == "Cilindro":
        c.create_rectangle(40, 30, 120, 110, fill=azul, outline="")
        c.create_oval(40, 95, 120, 125, fill=azul, outline=borde, width=2)
        c.create_line(40, 30, 40, 110, fill=borde, width=2)
        c.create_line(120, 30, 120, 110, fill=borde, width=2)
        c.create_oval(40, 15, 120, 45, fill="#cfe2f3", outline=borde, width=2)
    elif nombre == "Esfera":
        c.create_oval(30, 20, 130, 120, fill=azul, outline=borde, width=2)
        c.create_arc(30, 55, 130, 85, start=180, extent=180, style="arc", outline=borde, width=2)
        c.create_oval(55, 40, 75, 55, fill="white", outline="")
    elif nombre == "Pirámide":
        c.create_polygon(25, 110, 105, 110, 80, 15, fill=azul, outline=borde, width=2)
        c.create_polygon(105, 110, 140, 90, 80, 15, fill="#7aaedb", outline=borde, width=2)
    elif nombre == "Cubo":
        c.create_polygon(30, 50, 100, 50, 100, 120, 30, 120, fill=azul, outline=borde, width=2)
        c.create_polygon(30, 50, 60, 25, 130, 25, 100, 50, fill="#cfe2f3", outline=borde, width=2)
        c.create_polygon(100, 50, 130, 25, 130, 95, 100, 120, fill="#7aaedb", outline=borde, width=2)
    elif nombre == "Prisma":
        c.create_polygon(15, 60, 110, 60, 110, 120, 15, 120, fill=azul, outline=borde, width=2)
        c.create_polygon(15, 60, 45, 35, 140, 35, 110, 60, fill="#cfe2f3", outline=borde, width=2)
        c.create_polygon(110, 60, 140, 35, 140, 95, 110, 120, fill="#7aaedb", outline=borde, width=2)


# ------------------------------------------------------------------ vistas
class VentanaFigura(tk.Toplevel):
    """Ventana genérica: pide los datos de una figura y muestra volumen y superficie."""

    def __init__(self, padre, nombre: str, campos: list, clase_figura):
        super().__init__(padre)
        self.title(nombre)
        self.resizable(False, False)
        self.clase_figura = clase_figura
        canvas = tk.Canvas(self, width=150, height=135, bg="white", highlightthickness=0)
        canvas.grid(row=0, column=2, rowspan=len(campos) + 3, padx=10, pady=10)
        dibujar_figura(canvas, nombre)
        self.entradas = []
        for i, campo in enumerate(campos):
            tk.Label(self, text=f"{campo} (cm):").grid(row=i, column=0, padx=10, pady=5, sticky="w")
            entrada = tk.Entry(self, width=12)
            entrada.grid(row=i, column=1, padx=5, pady=5)
            self.entradas.append(entrada)
        fila = len(campos)
        tk.Button(self, text="Calcular", command=self.calcular).grid(row=fila, column=0, columnspan=2, pady=8)
        self.volumen = tk.Label(self, text="Volumen (cm³):")
        self.volumen.grid(row=fila + 1, column=0, columnspan=2, padx=10, sticky="w")
        self.superficie = tk.Label(self, text="Superficie (cm²):")
        self.superficie.grid(row=fila + 2, column=0, columnspan=2, padx=10, pady=(0, 10), sticky="w")

    def calcular(self):
        try:
            valores = [float(e.get()) for e in self.entradas]
            if any(v <= 0 for v in valores):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos mayores que cero.", parent=self)
            return
        figura = self.clase_figura(*valores)
        self.volumen.config(text=f"Volumen (cm³): {figura.get_volumen():.2f}")
        self.superficie.config(text=f"Superficie (cm²): {figura.get_superficie():.2f}")


class VentanaPrincipal:
    FIGURAS = {
        "Cilindro": (["Radio", "Altura"], Cilindro),
        "Esfera": (["Radio"], Esfera),
        "Pirámide": (["Base", "Altura", "Apotema"], Piramide),
        "Cubo": (["Arista"], Cubo),
        "Prisma": (["Largo", "Ancho", "Altura"], Prisma),
    }

    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        raiz.title("Figuras")
        raiz.resizable(False, False)
        tk.Label(raiz, text="Seleccione una figura geométrica",
                 font=("Arial", 11, "bold")).pack(padx=20, pady=(15, 5))
        marco = tk.Frame(raiz)
        marco.pack(padx=20, pady=(5, 20))
        for nombre in self.FIGURAS:
            tk.Button(marco, text=nombre, width=10,
                      command=lambda n=nombre: self.abrir(n)).pack(side="left", padx=4)

    def abrir(self, nombre: str):
        campos, clase = self.FIGURAS[nombre]
        return VentanaFigura(self.raiz, nombre, campos, clase)


def main():
    raiz = tk.Tk()
    VentanaPrincipal(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
