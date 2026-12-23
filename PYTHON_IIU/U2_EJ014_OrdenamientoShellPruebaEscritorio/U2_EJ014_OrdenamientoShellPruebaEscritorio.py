import tkinter as tk
from tkinter import ttk, messagebox

# ---------- Colores ----------
CTE_COLOR_NORMAL = "#B0BEC5"     # gris: fuera del subgrupo actual
CTE_COLOR_GRUPO = "#64B5F6"      # azul: elementos del subgrupo (separados por gap)
CTE_COLOR_TOMAR = "#FFD54F"      # amarillo: elemento i que se toma (temp)
CTE_COLOR_COMPARA = "#EF5350"    # rojo: elemento arr[j-gap] que se compara
CTE_COLOR_HUECO = "#FFA726"      # naranja: posición j (hueco)
CTE_COLOR_DESPLAZA = "#AB47BC"   # morado: elemento desplazado
CTE_COLOR_INSERTA = "#66BB6A"    # verde: temp insertado / ordenado


# ---------- Lógica: genera todos los pasos del algoritmo ----------
def generar_pasos(datos_dat):
    arr_dat = datos_dat[:]
    n_dat = len(arr_dat)
    pasos_dat = []

    def agregar(msg_dat, kind_dat="info", gap=None, i_dat=None, j_dat=None, temp_dat=None, comp_dat=()):
        pasos_dat.append({
            "arr": arr_dat[:], "msg": msg_dat, "kind": kind_dat,
            "gap": gap, "i": i_dat, "j": j_dat, "temp": temp_dat, "comp": comp_dat,
        })

    agregar("Arreglo original: " + " ".join(map(str, arr_dat)))

    gap = n_dat // 2
    while gap > 0:
        agregar(f"=== Nuevo incremento: gap = {gap} ===", gap=gap)

        for i_dat in range(gap, n_dat):
            temp_dat = arr_dat[i_dat]
            j_dat = i_dat
            agregar(f"i = {i_dat}: se guarda temp = arr[{i_dat}] = {temp_dat}",
                    "tomar", gap, i_dat, j_dat, temp_dat)

            while j_dat >= gap:
                agregar(f"Comparar arr[{j_dat - gap}] = {arr_dat[j_dat - gap]} con temp = {temp_dat}",
                        "comparar", gap, i_dat, j_dat, temp_dat, (j_dat - gap, j_dat))
                if arr_dat[j_dat - gap] > temp_dat:
                    valor_dat = arr_dat[j_dat - gap]
                    arr_dat[j_dat] = valor_dat
                    agregar(f"{valor_dat} > {temp_dat}: se desplaza {valor_dat} de la posición "
                            f"{j_dat - gap} a la {j_dat}",
                            "desplazar", gap, i_dat, j_dat, temp_dat, (j_dat - gap, j_dat))
                    j_dat -= gap
                else:
                    agregar(f"{arr_dat[j_dat - gap]} no es mayor que {temp_dat}: se detiene",
                            "detener", gap, i_dat, j_dat, temp_dat, (j_dat - gap, j_dat))
                    break

            arr_dat[j_dat] = temp_dat
            agregar(f"Se inserta temp = {temp_dat} en la posición {j_dat}",
                    "insertar", gap, i_dat, j_dat, temp_dat, (j_dat,))

        gap //= 2

    agregar("¡Arreglo ordenado! " + " ".join(map(str, arr_dat)), "fin")
    return pasos_dat


# ---------- Interfaz ----------
class AppShell:
    ANCHO, ALTO = 800, 380

    def __init__(self, root_dat):
        self.root = root_dat
        root_dat.title("Ordenación Shell - paso a paso")
        root_dat.resizable(False, False)

        self.pasos = []
        self.indice = 0
        self.auto = False
        self.after_id = None

        # Entrada de datos
        top_dat = ttk.Frame(root_dat, padding=8)
        top_dat.pack(fill="x")
        ttk.Label(top_dat, text="Datos (separados por espacio):").pack(side="left")
        self.entrada = ttk.Entry(top_dat, width=30)
        self.entrada.insert(0, "64 25 12 22 11")
        self.entrada.pack(side="left", padx=6)
        ttk.Button(top_dat, text="Cargar", command=self.cargar).pack(side="left")

        # Canvas
        self.canvas = tk.Canvas(root_dat, width=self.ANCHO, height=self.ALTO,
                                bg="white", highlightthickness=1,
                                highlightbackground="#999")
        self.canvas.pack(padx=8)

        # Información del paso
        self.lbl_info = ttk.Label(root_dat, text="", font=("Segoe UI", 11, "bold"),
                                  wraplength=780)
        self.lbl_info.pack(pady=(6, 0))
        self.lbl_vars = ttk.Label(root_dat, text="", font=("Consolas", 10))
        self.lbl_vars.pack()
        self.lbl_paso = ttk.Label(root_dat, text="")
        self.lbl_paso.pack()

        # Botones
        bar_dat = ttk.Frame(root_dat, padding=6)
        bar_dat.pack()
        ttk.Button(bar_dat, text="⏮ Reiniciar", command=self.reiniciar).grid(row=0, column=0, padx=3)
        ttk.Button(bar_dat, text="◀ Anterior", command=self.anterior).grid(row=0, column=1, padx=3)
        ttk.Button(bar_dat, text="Siguiente ▶", command=self.siguiente).grid(row=0, column=2, padx=3)
        self.btn_auto = ttk.Button(bar_dat, text="▶ Reproducir", command=self.alternar_auto)
        self.btn_auto.grid(row=0, column=3, padx=3)
        ttk.Label(bar_dat, text="Velocidad:").grid(row=0, column=4, padx=(12, 2))
        self.velocidad = tk.Scale(bar_dat, from_=200, to=2000, orient="horizontal",
                                  length=120, showvalue=False)
        self.velocidad.set(900)
        self.velocidad.grid(row=0, column=5)
        ttk.Label(bar_dat, text="(ms)").grid(row=0, column=6)

        # Registro de pasos
        frame_log_dat = ttk.Frame(root_dat, padding=(8, 0, 8, 8))
        frame_log_dat.pack(fill="both")
        self.log = tk.Listbox(frame_log_dat, height=6, font=("Consolas", 9))
        sb_dat = ttk.Scrollbar(frame_log_dat, command=self.log.yview)
        self.log.config(yscrollcommand=sb_dat.set)
        self.log.pack(side="left", fill="both", expand=True)
        sb_dat.pack(side="right", fill="y")

        # Leyenda
        leyenda_dat = ttk.Frame(root_dat, padding=(8, 0, 8, 8))
        leyenda_dat.pack()
        for color_dat, txt_dat in [(CTE_COLOR_GRUPO, "Subgrupo"), (CTE_COLOR_TOMAR, "temp (i)"),
                           (CTE_COLOR_COMPARA, "Comparado"), (CTE_COLOR_HUECO, "Posición j"),
                           (CTE_COLOR_DESPLAZA, "Desplazado"), (CTE_COLOR_INSERTA, "Insertado")]:
            tk.Label(leyenda_dat, bg=color_dat, width=2).pack(side="left", padx=(6, 2))
            ttk.Label(leyenda_dat, text=txt_dat).pack(side="left")

        self.cargar()

    # ----- Control -----
    def cargar(self):
        try:
            datos_dat = [int(x_dat) for x_dat in self.entrada.get().split()]
            if len(datos_dat) < 2:
                raise ValueError
            if any(d_dat < 0 for d_dat in datos_dat):
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "Ingresa al menos 2 números enteros "
                                          "positivos separados por espacios.")
            return
        self.detener_auto()
        self.pasos = generar_pasos(datos_dat)
        self.indice = 0
        self.log.delete(0, "end")
        self.mostrar()

    def reiniciar(self):
        self.detener_auto()
        self.indice = 0
        self.mostrar()

    def siguiente(self):
        if self.indice < len(self.pasos) - 1:
            self.indice += 1
            self.mostrar()
        else:
            self.detener_auto()

    def anterior(self):
        if self.indice > 0:
            self.indice -= 1
            self.mostrar()

    def alternar_auto(self):
        if self.auto:
            self.detener_auto()
        else:
            if self.indice >= len(self.pasos) - 1:
                self.indice = 0
            self.auto = True
            self.btn_auto.config(text="⏸ Pausar")
            self.ciclo_auto()

    def ciclo_auto(self):
        if not self.auto:
            return
        if self.indice < len(self.pasos) - 1:
            self.indice += 1
            self.mostrar()
            self.after_id = self.root.after(self.velocidad.get(), self.ciclo_auto)
        else:
            self.detener_auto()

    def detener_auto(self):
        self.auto = False
        self.btn_auto.config(text="▶ Reproducir")
        if self.after_id:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    # ----- Dibujo -----
    def mostrar(self):
        p_dat = self.pasos[self.indice]
        self.dibujar(p_dat)

        self.lbl_info.config(text=p_dat["msg"])
        gap = p_dat["gap"] if p_dat["gap"] is not None else "-"
        i_dat = p_dat["i"] if p_dat["i"] is not None else "-"
        j_dat = p_dat["j"] if p_dat["j"] is not None else "-"
        temp_dat = p_dat["temp"] if p_dat["temp"] is not None else "-"
        self.lbl_vars.config(text=f"gap = {gap}   i = {i_dat}   j = {j_dat}   temp = {temp_dat}")
        self.lbl_paso.config(text=f"Paso {self.indice} de {len(self.pasos) - 1}")

        # Registro acumulado hasta el paso actual
        self.log.delete(0, "end")
        for k_dat in range(self.indice + 1):
            self.log.insert("end", f"{k_dat:>3}. {self.pasos[k_dat]['msg']}")
        self.log.see("end")

    def color_barra(self, idx_dat, p_dat):
        kind_dat, gap, i_dat, j_dat, comp_dat = p_dat["kind"], p_dat["gap"], p_dat["i"], p_dat["j"], p_dat["comp"]

        if kind_dat == "fin":
            return CTE_COLOR_INSERTA
        if gap is None:
            return CTE_COLOR_NORMAL

        color_dat = CTE_COLOR_NORMAL
        # Subgrupo del incremento actual (mismo residuo que i)
        if i_dat is not None and idx_dat % gap == i_dat % gap:
            color_dat = CTE_COLOR_GRUPO

        if kind_dat == "tomar" and idx_dat == i_dat:
            color_dat = CTE_COLOR_TOMAR
        elif kind_dat == "comparar":
            if idx_dat == comp_dat[0]:
                color_dat = CTE_COLOR_COMPARA
            elif idx_dat == comp_dat[1]:
                color_dat = CTE_COLOR_HUECO
        elif kind_dat == "desplazar":
            if idx_dat == comp_dat[1]:
                color_dat = CTE_COLOR_DESPLAZA
            elif idx_dat == comp_dat[0]:
                color_dat = CTE_COLOR_HUECO
        elif kind_dat == "detener":
            if idx_dat == comp_dat[0]:
                color_dat = CTE_COLOR_COMPARA
            elif idx_dat == comp_dat[1]:
                color_dat = CTE_COLOR_HUECO
        elif kind_dat == "insertar" and idx_dat == comp_dat[0]:
            color_dat = CTE_COLOR_INSERTA
        return color_dat

    def dibujar(self, p_dat):
        c_dat = self.canvas
        c_dat.delete("all")
        arr_dat = p_dat["arr"]
        n_dat = len(arr_dat)
        maximo_dat = max(max(arr_dat), 1)

        margen_izq_dat, margen_der_dat = 30, 150       # espacio a la derecha para temp
        base_y_dat = self.ALTO - 40
        alto_max_dat = self.ALTO - 110
        area_dat = self.ANCHO - margen_izq_dat - margen_der_dat
        ancho_slot_dat = area_dat / n_dat
        ancho_barra_dat = min(ancho_slot_dat * 0.7, 90)

        # Línea base
        c_dat.create_line(margen_izq_dat - 10, base_y_dat, margen_izq_dat + area_dat, base_y_dat, fill="#555")

        for idx_dat, val_dat in enumerate(arr_dat):
            x_centro_dat = margen_izq_dat + ancho_slot_dat * idx_dat + ancho_slot_dat / 2
            x1_dat, x2_dat = x_centro_dat - ancho_barra_dat / 2, x_centro_dat + ancho_barra_dat / 2
            h_dat = max(10, (val_dat / maximo_dat) * alto_max_dat)
            y1_dat = base_y_dat - h_dat
            c_dat.create_rectangle(x1_dat, y1_dat, x2_dat, base_y_dat,
                               fill=self.color_barra(idx_dat, p_dat), outline="#37474F", width=2)
            c_dat.create_text(x_centro_dat, y1_dat - 12, text=str(val_dat), font=("Segoe UI", 12, "bold"))
            c_dat.create_text(x_centro_dat, base_y_dat + 16, text=f"[{idx_dat}]", font=("Consolas", 10))

        # Flechas / marcas de i y j
        if p_dat["i"] is not None and p_dat["kind"] != "fin":
            self.marca(p_dat["i"], "i", "#F9A825", margen_izq_dat, ancho_slot_dat, base_y_dat + 32)
        if p_dat["j"] is not None and p_dat["kind"] in ("comparar", "desplazar", "detener", "insertar"):
            pos_dat = p_dat["comp"][0] if p_dat["kind"] == "insertar" else p_dat["j"]
            self.marca(pos_dat, "j", "#EF6C00", margen_izq_dat, ancho_slot_dat, base_y_dat + 32, desplazar=14)

        # Recuadro de temp
        if p_dat["temp"] is not None and p_dat["kind"] != "fin":
            tx_dat = margen_izq_dat + area_dat + 40
            ht_dat = max(10, (p_dat["temp"] / maximo_dat) * alto_max_dat)
            c_dat.create_text(tx_dat + 35, 25, text="temp", font=("Segoe UI", 11, "bold"))
            c_dat.create_rectangle(tx_dat, base_y_dat - ht_dat, tx_dat + 70, base_y_dat,
                               fill=CTE_COLOR_TOMAR, outline="#37474F", width=2, dash=(4, 2))
            c_dat.create_text(tx_dat + 35, base_y_dat - ht_dat - 12, text=str(p_dat["temp"]),
                          font=("Segoe UI", 12, "bold"))

        # Título del gap
        if p_dat["gap"] is not None:
            c_dat.create_text(10, 12, anchor="w", text=f"Incremento (gap) = {p_dat['gap']}",
                          font=("Segoe UI", 12, "bold"), fill="#1565C0")

    def marca(self, idx_dat, texto_dat, color_dat, margen_izq_dat, ancho_slot_dat, y_dat, desplazar=0):
        x_dat = margen_izq_dat + ancho_slot_dat * idx_dat + ancho_slot_dat / 2 + desplazar
        self.canvas.create_text(x_dat, y_dat, text=f"▲{texto_dat}", fill=color_dat,
                                font=("Segoe UI", 10, "bold"))


if __name__ == "__main__":
    root_dat = tk.Tk()
    AppShell(root_dat)
    root_dat.mainloop()
