import tkinter as tk
from tkinter import messagebox

# ---------- Colores ----------
CTE_COLOR_NORMAL = "#4A90D9"
CTE_COLOR_COMPARA = "#F5C518"
CTE_COLOR_INTERCAMBIO = "#E74C3C"
CTE_COLOR_ORDENADO = "#2ECC71"

# ---------- Estado global de la simulación ----------
estado_dat = {
    "pasos": [],
    "indice": -1,
    "auto": False,
    "after_id": None,
}

widgets_dat = {}


# =====================================================
#  LÓGICA: genera todos los pasos de la prueba de escritorio
# =====================================================
def arreglo_a_texto(arr_dat):
    return " ".join(str(x_dat) for x_dat in arr_dat)


def generar_pasos(datos_dat):
    """Ejecuta burbuja y guarda cada paso para poder simularlo."""
    arr_dat = list(datos_dat)
    n_dat = len(arr_dat)
    pasos_dat = []
    ordenados_dat = set()
    total_intercambios_dat = 0

    pasos_dat.append({
        "arr": arr_dat[:], "comp": (), "ordenados": set(), "color": CTE_COLOR_NORMAL,
        "texto": f"Arreglo original: {arreglo_a_texto(arr_dat)}\n",
    })

    for i_dat in range(n_dat - 1):
        pasos_dat.append({
            "arr": arr_dat[:], "comp": (), "ordenados": set(ordenados_dat),
            "color": CTE_COLOR_NORMAL,
            "texto": f"PASADA {i_dat + 1}: i = {i_dat}",
        })
        hubo_intercambio_dat = False
        paso_dat = 1

        for j_dat in range(n_dat - 1 - i_dat):
            a_dat, b_dat = arr_dat[j_dat], arr_dat[j_dat + 1]
            if a_dat > b_dat:
                pasos_dat.append({
                    "arr": arr_dat[:], "comp": (j_dat, j_dat + 1), "ordenados": set(ordenados_dat),
                    "color": CTE_COLOR_COMPARA,
                    "texto": f"  Paso {paso_dat}: j = {j_dat} -> {a_dat} > {b_dat} (verdadero) -> intercambiar",
                })
                arr_dat[j_dat], arr_dat[j_dat + 1] = arr_dat[j_dat + 1], arr_dat[j_dat]
                total_intercambios_dat += 1
                hubo_intercambio_dat = True
                pasos_dat.append({
                    "arr": arr_dat[:], "comp": (j_dat, j_dat + 1), "ordenados": set(ordenados_dat),
                    "color": CTE_COLOR_INTERCAMBIO,
                    "texto": f"          arr[{j_dat}] <-> arr[{j_dat + 1}] -> {arreglo_a_texto(arr_dat)}",
                })
            else:
                pasos_dat.append({
                    "arr": arr_dat[:], "comp": (j_dat, j_dat + 1), "ordenados": set(ordenados_dat),
                    "color": CTE_COLOR_COMPARA,
                    "texto": f"  Paso {paso_dat}: j = {j_dat} -> {a_dat} > {b_dat} (falso) -> no intercambia",
                })
            paso_dat += 1

        ordenados_dat.add(n_dat - 1 - i_dat)
        if not hubo_intercambio_dat:
            ordenados_dat = set(range(n_dat))
        pasos_dat.append({
            "arr": arr_dat[:], "comp": (), "ordenados": set(ordenados_dat),
            "color": CTE_COLOR_NORMAL,
            "texto": f"  Resultado: {arreglo_a_texto(arr_dat)}\n",
        })
        if not hubo_intercambio_dat:
            pasos_dat.append({
                "arr": arr_dat[:], "comp": (), "ordenados": set(ordenados_dat),
                "color": CTE_COLOR_NORMAL,
                "texto": "  No hubo intercambios -> el arreglo ya está ordenado\n",
            })
            break

    pasos_dat.append({
        "arr": arr_dat[:], "comp": (), "ordenados": set(range(n_dat)), "color": CTE_COLOR_NORMAL,
        "texto": f"Total de intercambios: {total_intercambios_dat}\n\n"
                 f"Arreglo ordenado: {arreglo_a_texto(arr_dat)}",
    })
    return pasos_dat


# =====================================================
#  DIBUJO: columnas verticales
# =====================================================
def dibujar_columnas(arr_dat, comp_dat, ordenados_dat, color_comp_dat):
    canvas_dat = widgets_dat["canvas"]
    canvas_dat.delete("all")
    n_dat = len(arr_dat)
    if n_dat == 0:
        return

    ancho_dat = int(canvas_dat["width"])
    alto_dat = int(canvas_dat["height"])
    margen_dat = 30
    base_dat = alto_dat - 40
    max_alto_dat = alto_dat - 100
    maximo_dat = max(arr_dat)
    espacio_dat = (ancho_dat - 2 * margen_dat) / n_dat
    ancho_col_dat = espacio_dat * 0.7

    for k_dat, valor_dat in enumerate(arr_dat):
        x0_dat = margen_dat + k_dat * espacio_dat + (espacio_dat - ancho_col_dat) / 2
        x1_dat = x0_dat + ancho_col_dat
        altura_dat = (valor_dat / maximo_dat) * max_alto_dat if maximo_dat > 0 else 0
        y0_dat = base_dat - altura_dat

        if k_dat in comp_dat:
            color_dat = color_comp_dat
        elif k_dat in ordenados_dat:
            color_dat = CTE_COLOR_ORDENADO
        else:
            color_dat = CTE_COLOR_NORMAL

        canvas_dat.create_rectangle(x0_dat, y0_dat, x1_dat, base_dat, fill=color_dat, outline="black", width=2)
        canvas_dat.create_text((x0_dat + x1_dat) / 2, y0_dat - 12, text=str(valor_dat),
                           font=("Arial", 14, "bold"))
        canvas_dat.create_text((x0_dat + x1_dat) / 2, base_dat + 15, text=f"arr[{k_dat}]",
                           font=("Arial", 10))
    canvas_dat.create_line(margen_dat - 10, base_dat, ancho_dat - margen_dat + 10, base_dat, width=2)


def mostrar_paso(i_dat):
    paso_dat = estado_dat["pasos"][i_dat]
    dibujar_columnas(paso_dat["arr"], paso_dat["comp"], paso_dat["ordenados"], paso_dat["color"])

    log_dat = widgets_dat["log"]
    log_dat.config(state="normal")
    log_dat.insert("end", paso_dat["texto"] + "\n")
    log_dat.see("end")
    log_dat.config(state="disabled")

    widgets_dat["estado"].config(text=f"Paso {i_dat} de {len(estado_dat['pasos']) - 1}")


# =====================================================
#  CONTROLES
# =====================================================
def leer_datos():
    texto_dat = widgets_dat["entrada"].get().replace(",", " ").split()
    try:
        datos_dat = [int(x_dat) for x_dat in texto_dat]
    except ValueError:
        messagebox.showerror("Error", "Escribe solo números enteros separados por espacios.")
        return None
    if len(datos_dat) < 2:
        messagebox.showerror("Error", "Escribe al menos 2 números.")
        return None
    if min(datos_dat) < 0:
        messagebox.showerror("Error", "Usa números enteros positivos.")
        return None
    if len(datos_dat) > 15:
        messagebox.showerror("Error", "Máximo 15 números.")
        return None
    return datos_dat


def pausar_auto():
    if estado_dat["after_id"] is not None:
        widgets_dat["ventana"].after_cancel(estado_dat["after_id"])
        estado_dat["after_id"] = None
    estado_dat["auto"] = False
    widgets_dat["btn_auto"].config(text="Automático")


def limpiar_log():
    widgets_dat["log"].config(state="normal")
    widgets_dat["log"].delete("1.0", "end")
    widgets_dat["log"].config(state="disabled")


def iniciar():
    """Lee los datos, genera los pasos y muestra el estado inicial."""
    pausar_auto()
    datos_dat = leer_datos()
    if datos_dat is None:
        return
    estado_dat["pasos"] = generar_pasos(datos_dat)
    estado_dat["indice"] = 0
    limpiar_log()
    mostrar_paso(0)


def siguiente():
    if not estado_dat["pasos"]:
        iniciar()
        return
    if estado_dat["indice"] < len(estado_dat["pasos"]) - 1:
        estado_dat["indice"] += 1
        mostrar_paso(estado_dat["indice"])
    else:
        pausar_auto()


def ciclo_auto():
    if not estado_dat["auto"]:
        return
    if estado_dat["indice"] >= len(estado_dat["pasos"]) - 1:
        pausar_auto()
        return
    siguiente()
    retraso_dat = widgets_dat["velocidad"].get()
    estado_dat["after_id"] = widgets_dat["ventana"].after(retraso_dat, ciclo_auto)


def alternar_auto():
    if estado_dat["auto"]:
        pausar_auto()
        return
    if not estado_dat["pasos"]:
        iniciar()
        if not estado_dat["pasos"]:
            return
    estado_dat["auto"] = True
    widgets_dat["btn_auto"].config(text="Pausar")
    ciclo_auto()


# =====================================================
#  INTERFAZ
# =====================================================
def crear_interfaz():
    ventana_dat = tk.Tk()
    ventana_dat.title("Ordenación Burbuja - Prueba de escritorio")
    widgets_dat["ventana"] = ventana_dat

    # Barra superior
    barra_dat = tk.Frame(ventana_dat)
    barra_dat.pack(pady=8)

    tk.Label(barra_dat, text="Datos:").pack(side="left")
    entrada_dat = tk.Entry(barra_dat, width=30)
    entrada_dat.insert(0, "64 25 12 22 11")
    entrada_dat.pack(side="left", padx=5)
    widgets_dat["entrada"] = entrada_dat

    tk.Button(barra_dat, text="Iniciar / Reiniciar", command=iniciar).pack(side="left", padx=3)
    tk.Button(barra_dat, text="Siguiente paso", command=siguiente).pack(side="left", padx=3)
    btn_auto_dat = tk.Button(barra_dat, text="Automático", command=alternar_auto)
    btn_auto_dat.pack(side="left", padx=3)
    widgets_dat["btn_auto"] = btn_auto_dat

    # Velocidad
    vel_dat = tk.Frame(ventana_dat)
    vel_dat.pack()
    tk.Label(vel_dat, text="Pausa entre pasos (ms):").pack(side="left")
    velocidad_dat = tk.Scale(vel_dat, from_=100, to=2000, orient="horizontal", length=200)
    velocidad_dat.set(800)
    velocidad_dat.pack(side="left")
    widgets_dat["velocidad"] = velocidad_dat

    # Leyenda
    leyenda_dat = tk.Frame(ventana_dat)
    leyenda_dat.pack(pady=4)
    for texto_dat, color_dat in [("Normal", CTE_COLOR_NORMAL), ("Comparando", CTE_COLOR_COMPARA),
                         ("Intercambio", CTE_COLOR_INTERCAMBIO), ("Ordenado", CTE_COLOR_ORDENADO)]:
        tk.Label(leyenda_dat, width=2, bg=color_dat).pack(side="left", padx=(10, 2))
        tk.Label(leyenda_dat, text=texto_dat).pack(side="left")

    # Canvas con columnas verticales
    canvas_dat = tk.Canvas(ventana_dat, width=700, height=360, bg="white",
                       highlightthickness=1, highlightbackground="gray")
    canvas_dat.pack(padx=10, pady=5)
    widgets_dat["canvas"] = canvas_dat

    widgets_dat["estado"] = tk.Label(ventana_dat, text="Pulsa 'Iniciar / Reiniciar'",
                                 font=("Arial", 11, "bold"))
    widgets_dat["estado"].pack()

    # Registro de la prueba de escritorio
    marco_log_dat = tk.Frame(ventana_dat)
    marco_log_dat.pack(padx=10, pady=8, fill="both", expand=True)
    scroll_dat = tk.Scrollbar(marco_log_dat)
    scroll_dat.pack(side="right", fill="y")
    log_dat = tk.Text(marco_log_dat, height=12, font=("Courier New", 10),
                  yscrollcommand=scroll_dat.set, state="disabled")
    log_dat.pack(side="left", fill="both", expand=True)
    scroll_dat.config(command=log_dat.yview)
    widgets_dat["log"] = log_dat

    return ventana_dat


def main():
    ventana_dat = crear_interfaz()
    iniciar()
    ventana_dat.mainloop()


if __name__ == "__main__":
    main()
