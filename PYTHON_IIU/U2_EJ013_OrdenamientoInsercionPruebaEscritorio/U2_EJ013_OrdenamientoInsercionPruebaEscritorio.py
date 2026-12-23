import tkinter as tk

class VisualizadorInsercion:
    def __init__(self, raiz_dat):
        self.raiz = raiz_dat
        self.raiz.title("Ordenamiento por Insercion")
        self.raiz.geometry("600x560")
        self.raiz.configure(bg="#fcf5f7")
        
        # Datos iniciales basados en tu codigo de C++
        self.arr = [64, 25, 12, 22, 11]
        self.n = len(self.arr)
        
        # Generar los pasos para la prueba de escritorio
        self.pasos = []
        self.generar_pasos()
        self.indice_paso = 0
        
        # Canvas para representar las barras verticales
        self.canvas = tk.Canvas(raiz_dat, width=520, height=200, bg="#ffffff", highlightthickness=1, highlightbackground="#e0c2cb")
        self.canvas.pack(pady=15)
        
        # Area de texto para la prueba de escritorio abajo
        self.texto_log = tk.Text(raiz_dat, height=12, width=70, bg="#ffffff", fg="#4a3b40", font=("Consolas", 9))
        self.texto_log.pack(pady=5)
        
        # Boton para avanzar en el ordenamiento
        self.boton = tk.Button(raiz_dat, text="Siguiente Paso", command=self.siguiente_paso, bg="#d87093", fg="#ffffff", font=("Arial", 10, "bold"), relief="flat", padx=10, pady=5)
        self.boton.pack(pady=10)
        
        # Mostrar el estado inicial
        self.actualizar_vista()

    def generar_pasos(self):
        arr_dat = list(self.arr)
        self.pasos.append({
            "array": list(arr_dat),
            "mensaje": f"Array inicial: {arr_dat}"
        })
        for i_dat in range(1, self.n):
            key_dat = arr_dat[i_dat]
            j_dat = i_dat - 1
            self.pasos.append({
                "array": list(arr_dat),
                "mensaje": f"Pasada {i_dat} (key = {key_dat}):"
            })
            while j_dat >= 0 and arr_dat[j_dat] > key_dat:
                self.pasos.append({
                    "array": list(arr_dat),
                    "mensaje": f"  {arr_dat[j_dat]} > {key_dat} -> Desplaza {arr_dat[j_dat]} a la derecha"
                })
                arr_dat[j_dat + 1] = arr_dat[j_dat]
                j_dat = j_dat - 1
            arr_dat[j_dat + 1] = key_dat
            self.pasos.append({
                "array": list(arr_dat),
                "mensaje": f"  Estado actual: {arr_dat}\n"
            })
        self.pasos.append({
            "array": list(arr_dat),
            "mensaje": f"Array final ordenado: {arr_dat}"
        })

    def actualizar_vista(self):
        if self.indice_paso < len(self.pasos):
            paso_dat = self.pasos[self.indice_paso]
            self.dibujar_barras(paso_dat["array"])
            self.texto_log.insert(tk.END, paso_dat["mensaje"] + "\n")
            self.texto_log.see(tk.END)
            self.indice_paso += 1
        else:
            self.boton.config(state=tk.DISABLED, text="Ordenamiento Finalizado")

    def siguiente_paso(self):
        self.actualizar_vista()

    def dibujar_barras(self, arreglo_actual_dat):
        self.canvas.delete("all")
        max_val_dat = max(self.arr)
        ancho_canvas_dat = 520
        n_dat = len(arreglo_actual_dat)
        ancho_barra_dat = ancho_canvas_dat // n_dat - 15
        
        for idx_dat, val_dat in enumerate(arreglo_actual_dat):
            x0_dat = idx_dat * (ancho_barra_dat + 15) + 25
            y0_dat = 180 - (val_dat / max_val_dat) * 130
            x1_dat = x0_dat + ancho_barra_dat
            y1_dat = 180
            
            # Dibujar barra vertical
            self.canvas.create_rectangle(x0_dat, y0_dat, x1_dat, y1_dat, fill="#d87093", outline="#c71585")
            # Mostrar el valor numerico encima de la barra
            self.canvas.create_text(x0_dat + ancho_barra_dat / 2, y0_dat - 10, text=str(val_dat), font=("Arial", 10, "bold"), fill="#555555")

if __name__ == "__main__":
    raiz_dat = tk.Tk()
    app_dat = VisualizadorInsercion(raiz_dat)
    raiz_dat.mainloop()
