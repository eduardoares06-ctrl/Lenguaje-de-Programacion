import tkinter as tk
from tkinter import font

class VisualizadorBurbuja(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ordenamiento Burbuja")
        self.geometry("750x620")
        self.configure(bg="#FDFBF7")  # Fondo crema suave

        # Array inicial basado en la prueba de escritorio
        self.numeros = [64, 25, 12, 22, 11]  #
        self.n = len(self.numeros)
        
        self.i = 0
        self.j = 0

        self.crear_interfaz()

    def crear_interfaz(self):
        fuente_titulo_dat = font.Font(family="Helvetica", size=14, weight="bold")
        fuente_texto_dat = font.Font(family="Helvetica", size=10)

        # Título principal
        titulo_dat = tk.Label(self, text="Metodo de Ordenamiento Burbuja", font=fuente_titulo_dat, bg="#FDFBF7", fg="#5C4B51")
        titulo_dat.pack(pady=10)

        # Canvas para representar los números mediante barras verticales
        self.canvas = tk.Canvas(self, width=500, height=240, bg="#FFFFFF", highlightthickness=1, highlightbackground="#E8DFD8")
        self.canvas.pack(pady=10)

        # Contenedor para el registro de la prueba de escritorio
        frame_texto_dat = tk.Frame(self, bg="#FDFBF7")
        frame_texto_dat.pack(pady=5, fill=tk.BOTH, expand=True, padx=20)

        self.texto_log = tk.Text(frame_texto_dat, height=10, width=80, font=fuente_texto_dat, bg="#FFFFFF", fg="#3A3A3A", relief=tk.SOLID, bd=1)
        self.texto_log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        scrollbar_dat = tk.Scrollbar(frame_texto_dat, command=self.texto_log.yview)
        scrollbar_dat.pack(side=tk.RIGHT, fill=tk.Y)
        self.texto_log.config(yscrollcommand=scrollbar_dat.set)

        # Botones de control con estilo delicado
        frame_botones_dat = tk.Frame(self, bg="#FDFBF7")
        frame_botones_dat.pack(pady=12)

        self.btn_iniciar = tk.Button(frame_botones_dat, text="Reiniciar", font=fuente_texto_dat, bg="#E8C5C8", fg="#3A3A3A", relief=tk.RAISED, bd=1, padx=12, pady=5, command=self.reiniciar_simulacion)
        self.btn_iniciar.pack(side=tk.LEFT, padx=8)

        self.btn_siguiente = tk.Button(frame_botones_dat, text="Siguiente Paso", font=fuente_texto_dat, bg="#D8E2DC", fg="#3A3A3A", relief=tk.RAISED, bd=1, padx=12, pady=5, command=self.paso_burbuja)
        self.btn_siguiente.pack(side=tk.LEFT, padx=8)

        self.dibujar_barras()
        self.texto_log.insert(tk.END, f"Números almacenados en un array = {self.numeros}\n\nPrueba de escritorio\n\n")
        self.texto_log.insert(tk.END, f"Índices : números [0] = {self.numeros[0]}, números [1] = {self.numeros[1]}, números [2] = {self.numeros[2]}, números [3] = {self.numeros[3]}, números [4] = {self.numeros[4]}\n\n")

    def dibujar_barras(self, activo_j=-1):
        self.canvas.delete("all")
        ancho_canvas_dat = 500
        alto_canvas_dat = 240
        num_barras_dat = len(self.numeros)
        ancho_barra_dat = 45
        espacio_dat = 30
        ancho_total_dat = num_barras_dat * ancho_barra_dat + (num_barras_dat - 1) * espacio_dat
        inicio_x_dat = (ancho_canvas_dat - ancho_total_dat) / 2

        max_val_dat = max(self.numeros) if self.numeros else 100

        for idx_dat, val_dat in enumerate(self.numeros):
            x0_dat = inicio_x_dat + idx_dat * (ancho_barra_dat + espacio_dat)
            altura_barra_dat = (val_dat / max_val_dat) * 140
            y0_dat = alto_canvas_dat - 45 - altura_barra_dat
            x1_dat = x0_dat + ancho_barra_dat
            y1_dat = alto_canvas_dat - 45

            # Color destacado en tono rosa suave si la barra está siendo comparada
            if idx_dat == activo_j or idx_dat == activo_j + 1:
                color_dat = "#B5838D"
            else:
                color_dat = "#E5989B"

            # Dibujar barra vertical
            self.canvas.create_rectangle(x0_dat, y0_dat, x1_dat, y1_dat, fill=color_dat, outline="#6D6875")
            # Valor numérico encima de la barra
            self.canvas.create_text(x0_dat + ancho_barra_dat/2, y0_dat - 12, text=str(val_dat), font=("Helvetica", 10, "bold"), fill="#5C4B51")
            # Índice debajo de la barra
            self.canvas.create_text(x0_dat + ancho_barra_dat/2, alto_canvas_dat - 25, text=f"[{idx_dat}]", font=("Helvetica", 9), fill="#6D6875")

    def reiniciar_simulacion(self):
        self.numeros = [64, 25, 12, 22, 11]  #[cite: 2]
        self.i = 0
        self.j = 0
        self.texto_log.delete("1.0", tk.END)
        self.texto_log.insert(tk.END, f"Números almacenados en un array = {self.numeros}\n\nPrueba de escritorio\n\n")
        self.texto_log.insert(tk.END, f"Índices : números [0] = {self.numeros[0]}, números [1] = {self.numeros[1]}, números [2] = {self.numeros[2]}, números [3] = {self.numeros[3]}, números [4] = {self.numeros[4]}\n\n")
        self.dibujar_barras()

    def paso_burbuja(self):
        if self.i >= self.n - 1:
            self.texto_log.insert(tk.END, f"\nResultado final: {self.numeros}\n")
            self.dibujar_barras()
            return

        if self.j >= self.n - 1 - self.i:
            self.texto_log.insert(tk.END, f"Resultado: {self.numeros}\n\n")
            self.i += 1
            self.j = 0
            if self.i >= self.n - 1:
                self.texto_log.insert(tk.END, f"Resultado final: {self.numeros}\n")
                self.dibujar_barras()
                return

        if self.j == 0:
            self.texto_log.insert(tk.END, f"Pasada {self.i + 1} (i = {self.i}), j varía de 0 a {self.n - 2 - self.i}:\n\n")

        val1_dat = self.numeros[self.j]
        val2_dat = self.numeros[self.j + 1]
        
        self.dibujar_barras(activo_j=self.j)

        if val1_dat > val2_dat:
            self.texto_log.insert(tk.END, f"j = {self.j}: {val1_dat} > {val2_dat}? Sí. Intercambio -> ")
            self.numeros[self.j], self.numeros[self.j + 1] = self.numeros[self.j + 1], self.numeros[self.j]
            self.texto_log.insert(tk.END, f"{self.numeros}\n\n")
        else:
            self.texto_log.insert(tk.END, f"j = {self.j}: {val1_dat} > {val2_dat}? No.\n\n")

        self.j += 1
        self.texto_log.see(tk.END)
        self.dibujar_barras()

if __name__ == "__main__":
    app_dat = VisualizadorBurbuja()
    app_dat.mainloop()
