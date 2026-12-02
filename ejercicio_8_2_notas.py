"""
Ejercicio 8.2 - Componentes gráficos (Bermón, pág. 483)
Programa con interfaz gráfica que recibe las cinco notas de un estudiante y
calcula el promedio, la desviación estándar, la nota mayor y la nota menor.

Ejercicio propuesto (pág. 494):
- Mostrar un mensaje de alerta cuando se ingresen datos que no sean numéricos.
- Las cinco notas son obligatorias: alerta cuando una nota no ha sido ingresada.

Agregado: nombre del estudiante y estado final (aprobado si el promedio es >= 3.0).

Autor: Emmanuel Giraldo Monsalve
"""
import statistics
import tkinter as tk
from tkinter import messagebox


class Notas:
    """Modelo: guarda las notas de un estudiante y calcula sus estadísticas."""

    NOTA_MINIMA = 0.0
    NOTA_MAXIMA = 5.0
    NOTA_APROBATORIA = 3.0

    def __init__(self, estudiante: str, notas: list):
        self.estudiante = estudiante
        self.notas = notas

    def calcular_promedio(self) -> float:
        return statistics.mean(self.notas)

    def calcular_desviacion(self) -> float:
        return statistics.stdev(self.notas)

    def calcular_mayor(self) -> float:
        return max(self.notas)

    def calcular_menor(self) -> float:
        return min(self.notas)

    def estado(self) -> str:
        return "Aprobado" if self.calcular_promedio() >= self.NOTA_APROBATORIA else "Reprobado"


class VentanaNotas:
    """Vista y controlador: ventana para ingresar las notas y ver los resultados."""

    def __init__(self, raiz: tk.Tk):
        self.raiz = raiz
        raiz.title("Calculadora de Notas")
        raiz.resizable(False, False)

        tk.Label(raiz, text="Estudiante:").grid(row=0, column=0, padx=10, pady=5, sticky="w")
        self.campo_estudiante = tk.Entry(raiz, width=22)
        self.campo_estudiante.grid(row=0, column=1, padx=10, pady=5)

        self.campos_notas = []
        for i in range(5):
            tk.Label(raiz, text=f"Nota {i + 1}:").grid(row=i + 1, column=0, padx=10, pady=5, sticky="w")
            campo = tk.Entry(raiz, width=22)
            campo.grid(row=i + 1, column=1, padx=10, pady=5)
            self.campos_notas.append(campo)

        tk.Button(raiz, text="Calcular", command=self.calcular, bg="#4CAF50", fg="white",
                  font=("Arial", 10, "bold")).grid(row=6, column=0, padx=10, pady=12, sticky="ew")
        tk.Button(raiz, text="Limpiar", command=self.limpiar, bg="#f44336", fg="white",
                  font=("Arial", 10, "bold")).grid(row=6, column=1, padx=10, pady=12, sticky="ew")

        self.etiquetas = {}
        for fila, clave in enumerate(["Promedio", "Desviación estándar", "Nota mayor",
                                      "Nota menor", "Estado"], start=7):
            etiqueta = tk.Label(raiz, text=f"{clave}:", font=("Arial", 10))
            etiqueta.grid(row=fila, column=0, columnspan=2, padx=10, pady=3, sticky="w")
            self.etiquetas[clave] = etiqueta

    def leer_notas(self):
        """Valida los campos (ejercicio propuesto) y devuelve la lista de notas, o None si hay error."""
        notas = []
        for i, campo in enumerate(self.campos_notas, start=1):
            texto = campo.get().strip()
            if not texto:
                messagebox.showwarning("Campo vacío", f"Error: la nota {i} no ha sido ingresada.")
                campo.focus_set()
                return None
            try:
                valor = float(texto)
            except ValueError:
                messagebox.showwarning("Error de validación",
                                       f"La nota {i} no es numérica. Ingrese solo datos numéricos.")
                campo.focus_set()
                return None
            if not Notas.NOTA_MINIMA <= valor <= Notas.NOTA_MAXIMA:
                messagebox.showwarning("Fuera de rango", f"La nota {i} debe estar entre 0 y 5.")
                campo.focus_set()
                return None
            notas.append(valor)
        return notas

    def calcular(self):
        notas = self.leer_notas()
        if notas is None:
            return
        modelo = Notas(self.campo_estudiante.get().strip() or "Sin nombre", notas)
        self.etiquetas["Promedio"].config(text=f"Promedio: {modelo.calcular_promedio():.2f}")
        self.etiquetas["Desviación estándar"].config(
            text=f"Desviación estándar: {modelo.calcular_desviacion():.2f}")
        self.etiquetas["Nota mayor"].config(text=f"Nota mayor: {modelo.calcular_mayor():.2f}")
        self.etiquetas["Nota menor"].config(text=f"Nota menor: {modelo.calcular_menor():.2f}")
        color = "#2e7d32" if modelo.estado() == "Aprobado" else "#c62828"
        self.etiquetas["Estado"].config(text=f"Estado de {modelo.estudiante}: {modelo.estado()}", fg=color)

    def limpiar(self):
        self.campo_estudiante.delete(0, tk.END)
        for campo in self.campos_notas:
            campo.delete(0, tk.END)
        for clave, etiqueta in self.etiquetas.items():
            etiqueta.config(text=f"{clave}:", fg="black")


def main():
    raiz = tk.Tk()
    VentanaNotas(raiz)
    raiz.mainloop()


if __name__ == "__main__":
    main()
