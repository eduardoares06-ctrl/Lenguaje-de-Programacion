import tkinter as tk
from tkinter import font

class VisualizadorShell(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ordenamiento por Insercion con Incremento Shell")
        self.geometry("780x660")
        self.configure(bg="#FDFBF7")

        self.array_original = [64, 25, 12, 22, 11]
        self.reiniciar_estado()
        self.crear_interfaz()

    def reiniciar_estado(self):
        self.numeros = list(self.array_original)
        self.n = len(self.numeros)
        self.gap = self.n // 2
        self.pasada = 1
        self.i = self.gap
        self.temp = self.numeros[self.i] if self.i < self.n else 0
        self.j = self.i
        self.fase = "INICIO_PASADA"
        self.activo_idx1 = -1
        self.activo_idx2 = -1

    def crear_interfaz(self):
        fuente_titulo_dat = font.Font(family="Helvetica", size=13, weight="bold")
        fuente_texto_dat = font.Font(family="Helvetica", size=10)

        titulo_dat = tk.Label(self, text="Metodo de Ordenacion Shell", font=fuente_titulo_dat, bg="#FDFBF7", fg="#5C4B51")
        titulo_dat.pack(pady=10)

        self.canvas = tk.Canvas(self, width=520, height=220, bg="#FFFFFF", highlightthickness=1, highlightbackground="#E8DFD8")
        self.canvas.pack(pady=5)

        frame_texto_dat = tk.Frame(self, bg="#FDFBF7")
        frame_texto_dat.pack(pady=5, fill=tk.BOTH, expand=True, padx=20)

        self.texto_log = tk.Text(frame_texto_dat, height=11, width=85, font=fuente_texto_dat, bg="#FFFFFF", fg="#3A3A3A", relief=tk.SOLID, bd=1)
        self.texto_log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar_dat = tk.Scrollbar(frame_texto_dat, command=self.texto_log.yview)
        scrollbar_dat.pack(side=tk.RIGHT, fill=tk.Y)
        self.texto_log.config(yscrollcommand=scrollbar_dat.set)

        frame_botones_dat = tk.Frame(self, bg="#FDFBF7")
        frame_botones_dat.pack(pady=12)

        self.btn_reiniciar = tk.Button(frame_botones_dat, text="Reiniciar", font=fuente_texto_dat, bg="#E8C5C8", fg="#3A3A3A", relief=tk.RAISED, bd=1, padx=12, pady=5, command=self.reiniciar_simulacion)
        self.btn_reiniciar.pack(side=tk.LEFT, padx=8)

        self.btn_siguiente = tk.Button(frame_botones_dat, text="Siguiente Paso", font=fuente_texto_dat, bg="#D8E2DC", fg="#3A3A3A", relief=tk.RAISED, bd=1, padx=12, pady=5, command=self.paso_shell)
        self.btn_siguiente.pack(side=tk.LEFT, padx=8)

        self.dibujar_barras()
        self.imprimir_inicio()

    def imprimir_inicio(self):
        self.texto_log.insert(tk.END, "Ejemplo\n\n")
        self.texto_log.insert(tk.END, f"Numeros almacenados en un array = {self.array_original}\n\n")
        self.texto_log.insert(tk.END, "Prueba de escritorio\n\n")
        self.texto_log.insert(tk.END, f"Indices : numeros [0] = {self.numeros[0]}, numeros [1] = {self.numeros[1]}, numeros [2] = {self.numeros[2]}, numeros [3] = {self.numeros[3]}, numeros [4] = {self.numeros[4]}\n\n")
        self.texto_log.insert(tk.END, f"Pasada {self.pasada}: Incremento (gap) = {self.gap}\n\n")

    def dibujar_barras(self):
        self.canvas.delete("all")
        ancho_canvas_dat = 520
        alto_canvas_dat = 220
        num_barras_dat = len(self.numeros)
        ancho_barra_dat = 45
        espacio_dat = 30
        ancho_total_dat = num_barras_dat * ancho_barra_dat + (num_barras_dat - 1) * espacio_dat
        inicio_x_dat = (ancho_canvas_dat - ancho_total_dat) / 2

        max_val_dat = max(self.numeros) if self.numeros else 100

        for idx_dat, val_dat in enumerate(self.numeros):
            x0_dat = inicio_x_dat + idx_dat * (ancho_barra_dat + espacio_dat)
            altura_barra_dat = (val_dat / max_val_dat) * 130
            y0_dat = alto_canvas_dat - 45 - altura_barra_dat
            x1_dat = x0_dat + ancho_barra_dat
            y1_dat = alto_canvas_dat - 45

            if idx_dat == self.activo_idx1 or idx_dat == self.activo_idx2:
                color_dat = "#B5838D"
            else:
                color_dat = "#E5989B"

            self.canvas.create_rectangle(x0_dat, y0_dat, x1_dat, y1_dat, fill=color_dat, outline="#6D6875")
            self.canvas.create_text(x0_dat + ancho_barra_dat/2, y0_dat - 12, text=str(val_dat), font=("Helvetica", 10, "bold"), fill="#5C4B51")
            self.canvas.create_text(x0_dat + ancho_barra_dat/2, alto_canvas_dat - 25, text=f"[{idx_dat}]", font=("Helvetica", 9), fill="#6D6875")

    def reiniciar_simulacion(self):
        self.reiniciar_estado()
        self.btn_siguiente.config(state=tk.NORMAL)
        self.texto_log.delete("1.0", tk.END)
        self.dibujar_barras()
        self.imprimir_inicio()

    def paso_shell(self):
        if self.gap <= 0:
            return

        if self.fase == "INICIO_PASADA":
            if self.i < self.n:
                self.temp = self.numeros[self.i]
                self.j = self.i
                self.texto_log.insert(tk.END, f"i = {self.i} (temp = {self.temp}):\n")
                self.fase = "COMPARAR"
            else:
                self.texto_log.insert(tk.END, f"Resultado Pasada {self.pasada}: {self.numeros}\n\n" + "-"*35 + "\n\n")
                self.gap //= 2
                self.pasada += 1
                self.i = self.gap
                if self.gap > 0:
                    self.texto_log.insert(tk.END, f"Pasada {self.pasada}: Incremento (gap) = {self.gap}\n\n")
                else:
                    self.texto_log.insert(tk.END, f"Resultado final: {self.numeros}\n")
                    self.btn_siguiente.config(state=tk.DISABLED)
                self.dibujar_barras()
                self.texto_log.see(tk.END)
                return

        if self.fase == "COMPARAR":
            if self.j >= self.gap and self.numeros[self.j - self.gap] > self.temp:
                self.activo_idx1 = self.j - self.gap
                self.activo_idx2 = self.j
                self.texto_log.insert(tk.END, f"  Compara con indice {self.j - self.gap} (j = {self.j}): ¿{self.numeros[self.j - self.gap]} > {self.temp}? Si. Desplaza {self.numeros[self.j - self.gap]} a la posicion {self.j} -> ")
                self.numeros[self.j] = self.numeros[self.j - self.gap]
                self.j -= self.gap
                self.texto_log.insert(tk.END, f"{self.numeros}\n")
            else:
                idx_comp_dat = self.j - self.gap if self.j >= self.gap else 0
                self.activo_idx1 = idx_comp_dat
                self.activo_idx2 = self.j
                if self.j >= self.gap:
                    self.texto_log.insert(tk.END, f"  Compara con indice {self.j - self.gap} (j = {self.j}): ¿{self.numeros[self.j - self.gap]} > {self.temp}? No.\n")
                
                if self.j == self.i:
                    self.texto_log.insert(tk.END, f"  Se mantiene -> {self.numeros}\n\n")
                else:
                    self.numeros[self.j] = self.temp
                    self.texto_log.insert(tk.END, f"  Inserta temp en posicion {self.j} -> {self.numeros}\n\n")
                
                self.i += 1
                self.fase = "INICIO_PASADA"
                self.activo_idx1 = -1
                self.activo_idx2 = -1

        self.dibujar_barras()
        self.texto_log.see(tk.END)

if __name__ == "__main__":
    app_dat = VisualizadorShell()
    app_dat.mainloop()
