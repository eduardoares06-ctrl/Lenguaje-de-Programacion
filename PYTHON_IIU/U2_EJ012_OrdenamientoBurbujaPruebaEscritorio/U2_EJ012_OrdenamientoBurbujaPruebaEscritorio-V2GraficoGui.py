import tkinter as tk
from tkinter import messagebox

CTE_NUMEROS_INICIALES = "64 25 12 22 11"

# ---------------------------------------------------------------
# PALETA DE COLORES (rosa / celeste / morado)
# ---------------------------------------------------------------
CTE_FONDO        = "#f7f0fb"   # lila muy claro
CTE_TITULO       = "#6a1b9a"   # morado
CTE_BARRA_NORMAL = "#8e44ad"   # morado medio
CTE_BARRA_COMP   = "#4fc3f7"   # celeste
CTE_BARRA_INTER  = "#ec407a"   # rosa
CTE_BOTON        = "#8e44ad"   # morado
CTE_BOTON_TXT    = "white"
CTE_RESULTADO    = "#c2185b"   # rosa oscuro
CTE_FINAL        = "#7b1fa2"   # morado
CTE_TEXTO_NORMAL = "#6a1b9a"
CTE_TEXTO_ROJO   = "#ec407a"   # rosa (antes rojo)

# ---------------------------------------------------------------
# FUNCIONES DEL ALGORITMO
# ---------------------------------------------------------------
def formato(arreglo_dat):
    return "[" + ", ".join(str(x_dat) for x_dat in arreglo_dat) + "]"


def intercambiar(arreglo_dat, a_dat, b_dat):
    aux_dat = arreglo_dat[a_dat]
    arreglo_dat[a_dat] = arreglo_dat[b_dat]
    arreglo_dat[b_dat] = aux_dat


def ordenar_burbuja_con_eventos(numeros_dat):
    arreglo_dat = numeros_dat[:]
    n_dat = len(arreglo_dat)
    pasos_dat = []
    eventos_dat = []

    pasos_dat.append(("titulo", "Metodo de Ordenacion Burbuja"))
    pasos_dat.append(("normal", "Ejemplo: Numeros = " + formato(arreglo_dat)))
    pasos_dat.append(("normal", ""))
    pasos_dat.append(("rojo", "Prueba de escritorio:"))
    for k_dat in range(n_dat):
        pasos_dat.append(("normal", f"   Numeros[{k_dat}] = {arreglo_dat[k_dat]}"))

    for i_dat in range(n_dat - 1):
        pasos_dat.append(("normal", ""))
        pasos_dat.append(("rojo", f"Pasada {i_dat + 1}: (Cuando i={i_dat})  j varia 0 a {n_dat - 2 - i_dat}"))
        eventos_dat.append({"tipo": "pasada", "arreglo": arreglo_dat[:]})

        for j_dat in range(n_dat - 1 - i_dat):
            comparacion_dat = f"   j={j_dat}: {arreglo_dat[j_dat]}>{arreglo_dat[j_dat + 1]}?"
            eventos_dat.append({"tipo": "comparar", "i": j_dat, "j": j_dat + 1, "arreglo": arreglo_dat[:]})
            if arreglo_dat[j_dat] > arreglo_dat[j_dat + 1]:
                intercambiar(arreglo_dat, j_dat, j_dat + 1)
                pasos_dat.append(("normal", f"{comparacion_dat} Si, intercambio  <->  {formato(arreglo_dat)}"))
                eventos_dat.append({"tipo": "intercambio", "i": j_dat, "j": j_dat + 1, "arreglo": arreglo_dat[:]})
            else:
                pasos_dat.append(("normal", f"{comparacion_dat} No"))

        pasos_dat.append(("resultado", f"   Resultado: {formato(arreglo_dat)}"))

    pasos_dat.append(("normal", ""))
    pasos_dat.append(("final", f"Resultado final: {formato(arreglo_dat)}"))
    eventos_dat.append({"tipo": "fin", "arreglo": arreglo_dat[:]})
    return arreglo_dat, pasos_dat, eventos_dat


def leer_numeros(texto_dat):
    partes_dat = texto_dat.replace(",", " ").split()
    if len(partes_dat) < 2:
        raise ValueError("Ingresa al menos 2 numeros.")
    return [int(p_dat) for p_dat in partes_dat]


# ---------------------------------------------------------------
# INTERFAZ
# ---------------------------------------------------------------
def mostrar_pasos(salida_dat, pasos_dat):
    salida_dat.config(state="normal")
    salida_dat.delete("1.0", tk.END)
    for etiqueta_dat, texto_dat in pasos_dat:
        salida_dat.insert(tk.END, texto_dat + "\n", etiqueta_dat)
    salida_dat.config(state="disabled")


class AnimadorBarras:
    def __init__(self, canvas_dat):
        self.canvas = canvas_dat
        self.arreglo = []
        self.barras = []
        self.animando = False

    def dibujar(self, arreglo_dat, resaltar=None, intercambio=None):
        self.canvas.delete("all")
        self.arreglo = arreglo_dat[:]
        self.barras = []
        ancho_total_dat = int(self.canvas.winfo_width()) or 640
        alto_total_dat = int(self.canvas.winfo_height()) or 260
        margen_dat = 20
        if not arreglo_dat:
            return
        max_val_dat = max(arreglo_dat) or 1
        n_dat = len(arreglo_dat)
        espacio_dat = (ancho_total_dat - 2 * margen_dat) / n_dat
        ancho_barra_dat = min(espacio_dat * 0.7, 70)

        for idx_dat, valor_dat in enumerate(arreglo_dat):
            alto_dat = (valor_dat / max_val_dat) * (alto_total_dat - 60)
            x0_dat = margen_dat + idx_dat * espacio_dat + (espacio_dat - ancho_barra_dat) / 2
            x1_dat = x0_dat + ancho_barra_dat
            y1_dat = alto_total_dat - 30
            y0_dat = y1_dat - alto_dat

            color_dat = CTE_BARRA_NORMAL
            if resaltar and idx_dat in resaltar:
                color_dat = CTE_BARRA_COMP
            if intercambio and idx_dat in intercambio:
                color_dat = CTE_BARRA_INTER

            rect_dat = self.canvas.create_rectangle(x0_dat, y0_dat, x1_dat, y1_dat, fill=color_dat, outline="")
            texto_dat = self.canvas.create_text((x0_dat + x1_dat) / 2, y0_dat - 12,
                                            text=str(valor_dat),
                                            font=("Segoe UI", 10, "bold"),
                                            fill=CTE_TEXTO_NORMAL)
            self.barras.append((rect_dat, texto_dat))

    def animar_eventos(self, eventos_dat, al_terminar_dat=None):
        self.animando = True
        indice_dat = [0]

        def paso():
            if indice_dat[0] >= len(eventos_dat):
                self.animando = False
                if al_terminar_dat:
                    al_terminar_dat()
                return
            ev_dat = eventos_dat[indice_dat[0]]
            indice_dat[0] += 1

            if ev_dat["tipo"] == "comparar":
                self.dibujar(ev_dat["arreglo"], resaltar=(ev_dat["i"], ev_dat["j"]))
                delay_dat = 300
            elif ev_dat["tipo"] == "intercambio":
                self.dibujar(ev_dat["arreglo"], intercambio=(ev_dat["i"], ev_dat["j"]))
                delay_dat = 500
            elif ev_dat["tipo"] == "pasada":
                self.dibujar(ev_dat["arreglo"])
                delay_dat = 250
            else:
                self.dibujar(ev_dat["arreglo"])
                delay_dat = 300

            self.canvas.after(delay_dat, paso)

        paso()


# ---------------------------------------------------------------
# ACCIONES
# ---------------------------------------------------------------
def accion_ordenar(entrada_dat, salida_dat, lbl_resultado_dat, animador_dat):
    try:
        numeros_dat = leer_numeros(entrada_dat.get())
    except ValueError as error:
        messagebox.showerror("Dato invalido", f"Revisa los numeros ingresados.\n{error}")
        return
    if animador_dat.animando:
        return
    ordenado_dat, pasos_dat, eventos_dat = ordenar_burbuja_con_eventos(numeros_dat)
    mostrar_pasos(salida_dat, pasos_dat)
    lbl_resultado_dat.config(text="Ordenado: " + formato(ordenado_dat))
    animador_dat.dibujar(numeros_dat)
    animador_dat.animar_eventos(eventos_dat)


def accion_limpiar(entrada_dat, salida_dat, lbl_resultado_dat, animador_dat):
    entrada_dat.delete(0, tk.END)
    entrada_dat.insert(0, CTE_NUMEROS_INICIALES)
    salida_dat.config(state="normal")
    salida_dat.delete("1.0", tk.END)
    salida_dat.config(state="disabled")
    lbl_resultado_dat.config(text="")
    try:
        animador_dat.dibujar(leer_numeros(CTE_NUMEROS_INICIALES))
    except Exception:
        animador_dat.canvas.delete("all")


def crear_interfaz():
    ventana_dat = tk.Tk()
    ventana_dat.title("Metodo de Ordenacion Burbuja")
    ventana_dat.geometry("720x820")
    ventana_dat.configure(bg=CTE_FONDO)

    tk.Label(ventana_dat, text="Metodo de Ordenacion Burbuja",
             font=("Segoe UI", 18, "bold"), fg=CTE_TITULO, bg=CTE_FONDO).pack(pady=(15, 5))

    marco_dat = tk.Frame(ventana_dat, bg=CTE_FONDO)
    marco_dat.pack(pady=5)
    tk.Label(marco_dat, text="Numeros (separados por espacio):",
             font=("Segoe UI", 11), fg=CTE_TITULO, bg=CTE_FONDO).grid(row=0, column=0, padx=5)
    entrada_dat = tk.Entry(marco_dat, font=("Segoe UI", 12), width=28, justify="center",
                       fg=CTE_TITULO, highlightbackground="#ce93d8", highlightcolor=CTE_BARRA_INTER)
    entrada_dat.insert(0, CTE_NUMEROS_INICIALES)
    entrada_dat.grid(row=0, column=1, padx=5)

    marco_botones_dat = tk.Frame(ventana_dat, bg=CTE_FONDO)
    marco_botones_dat.pack(pady=8)

    lbl_resultado_dat = tk.Label(ventana_dat, text="", font=("Segoe UI", 13, "bold"),
                             fg=CTE_RESULTADO, bg=CTE_FONDO)

    # Canvas de barras
    marco_barras_dat = tk.Frame(ventana_dat, bg="white", bd=1, relief="solid")
    marco_barras_dat.pack(fill="x", padx=15, pady=(5, 10))
    canvas_dat = tk.Canvas(marco_barras_dat, bg="white", height=260, highlightthickness=0)
    canvas_dat.pack(fill="both", expand=True)
    animador_dat = AnimadorBarras(canvas_dat)

    # Cuadro de texto
    marco_texto_dat = tk.Frame(ventana_dat)
    marco_texto_dat.pack(fill="both", expand=True, padx=15, pady=5)
    barra_dat = tk.Scrollbar(marco_texto_dat)
    barra_dat.pack(side="right", fill="y")
    salida_dat = tk.Text(marco_texto_dat, font=("Consolas", 11), bg="white",
                     yscrollcommand=barra_dat.set, state="disabled", wrap="none")
    salida_dat.pack(side="left", fill="both", expand=True)
    barra_dat.config(command=salida_dat.yview)

    salida_dat.tag_config("titulo", foreground=CTE_TITULO,      font=("Consolas", 13, "bold"))
    salida_dat.tag_config("rojo",   foreground=CTE_TEXTO_ROJO,  font=("Consolas", 11, "bold"))
    salida_dat.tag_config("normal", foreground=CTE_TEXTO_NORMAL)
    salida_dat.tag_config("resultado", foreground="#4a148c", font=("Consolas", 11, "bold"))
    salida_dat.tag_config("final",  foreground=CTE_FINAL,       font=("Consolas", 12, "bold"))

    tk.Button(marco_botones_dat, text="Ordenar", font=("Segoe UI", 11, "bold"),
              bg=CTE_BOTON, fg=CTE_BOTON_TXT, activebackground=CTE_BARRA_INTER,
              activeforeground="white", width=12, relief="flat",
              command=lambda: accion_ordenar(entrada_dat, salida_dat, lbl_resultado_dat, animador_dat)).pack(side="left", padx=6)
    tk.Button(marco_botones_dat, text="Limpiar", font=("Segoe UI", 11),
              bg="#ce93d8", fg=CTE_TITULO, activebackground=CTE_BARRA_COMP,
              activeforeground="white", width=12, relief="flat",
              command=lambda: accion_limpiar(entrada_dat, salida_dat, lbl_resultado_dat, animador_dat)).pack(side="left", padx=6)

    lbl_resultado_dat.pack(pady=8)

    ventana_dat.update_idletasks()
    try:
        animador_dat.dibujar(leer_numeros(CTE_NUMEROS_INICIALES))
    except Exception:
        pass

    return ventana_dat


def main():
    ventana_dat = crear_interfaz()
    ventana_dat.mainloop()


if __name__ == "__main__":
    main()
