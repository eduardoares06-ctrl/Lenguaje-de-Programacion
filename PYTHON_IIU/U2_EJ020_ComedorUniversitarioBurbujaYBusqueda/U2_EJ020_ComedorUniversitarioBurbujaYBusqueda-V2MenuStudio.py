
import tkinter as tk
from tkinter import ttk, messagebox

CTE_FONDO = "#FFF5FA"
CTE_ROSA = "#E6A4C4"
CTE_ROSA_OSCURO = "#C8759E"
CTE_LILA = "#C9B5E8"
CTE_MORADO = "#80618F"
CTE_TEXTO = "#59445F"
CTE_BLANCO = "#FFFFFF"
CTE_VERDE = "#A6CDBB"

platos_originales_dat = [
    {"nombre": "Aji de gallina", "precio": 8, "unidades": 45},
    {"nombre": "Chairo", "precio": 5, "unidades": 60},
    {"nombre": "Trucha frita", "precio": 12, "unidades": 25},
    {"nombre": "Lomo saltado", "precio": 10, "unidades": 50},
    {"nombre": "Sopa de quinua", "precio": 4, "unidades": 70},
    {"nombre": "Pollo broaster", "precio": 9, "unidades": 40},
    {"nombre": "Cuy chactado", "precio": 25, "unidades": 8},
    {"nombre": "Tallarin saltado", "precio": 7, "unidades": 30}
]

for p_dat in platos_originales_dat:
    p_dat["ingreso"] = p_dat["precio"] * p_dat["unidades"]


def clave(p_dat):
    return (p_dat["ingreso"], p_dat["unidades"])


def burbuja(datos_dat):
    lista_dat = [p_dat.copy() for p_dat in datos_dat]
    comparaciones_dat = 0
    intercambios_dat = 0
    pasadas_dat = 0
    historial_dat = []

    n_dat = len(lista_dat)

    for i_dat in range(n_dat - 1):
        bandera_dat = False
        pasadas_dat += 1

        for j_dat in range(n_dat - 1 - i_dat):
            comparaciones_dat += 1

            if clave(lista_dat[j_dat]) < clave(lista_dat[j_dat + 1]):
                lista_dat[j_dat], lista_dat[j_dat + 1] = lista_dat[j_dat + 1], lista_dat[j_dat]
                intercambios_dat += 1
                bandera_dat = True

        historial_dat.append([p_dat["nombre"] for p_dat in lista_dat])

        if not bandera_dat:
            break

    return lista_dat, comparaciones_dat, intercambios_dat, pasadas_dat, historial_dat


ranking_dat, _, _, _, _ = burbuja(platos_originales_dat)

mejor_caso_dat = [p_dat.copy() for p_dat in ranking_dat]
peor_caso_dat = [p_dat.copy() for p_dat in reversed(ranking_dat)]

escenarios_dat = {
    "Original": platos_originales_dat,
    "Mejor caso": mejor_caso_dat,
    "Peor caso": peor_caso_dat
}

raiz_dat = tk.Tk()
raiz_dat.title("Menu Studio | Comedor Universitario")
raiz_dat.geometry("1250x850")
raiz_dat.minsize(1050, 750)
raiz_dat.configure(bg=CTE_FONDO)

estilo_dat = ttk.Style()
estilo_dat.theme_use("clam")

estilo_dat.configure(
    "Treeview",
    background=CTE_BLANCO,
    foreground=CTE_TEXTO,
    rowheight=32,
    fieldbackground=CTE_BLANCO,
    font=("Segoe UI", 10)
)

estilo_dat.configure(
    "Treeview.Heading",
    background=CTE_ROSA,
    foreground=CTE_TEXTO,
    font=("Segoe UI", 10, "bold")
)

estilo_dat.map(
    "Treeview",
    background=[("selected", CTE_LILA)],
    foreground=[("selected", CTE_TEXTO)]
)

escenario_actual_dat = "Original"
datos_actuales_dat = []
resultado_actual_dat = None

encabezado_dat = tk.Frame(raiz_dat, bg=CTE_FONDO)
encabezado_dat.pack(fill="x", padx=25, pady=(18, 10))

tk.Label(
    encabezado_dat,
    text="MENU STUDIO",
    font=("Segoe UI", 24, "bold"),
    bg=CTE_FONDO,
    fg=CTE_MORADO
).pack(anchor="w")

tk.Label(
    encabezado_dat,
    text="Sistema de analisis de ingresos del comedor universitario",
    font=("Segoe UI", 11),
    bg=CTE_FONDO,
    fg=CTE_TEXTO
).pack(anchor="w")

barra_dat = tk.Frame(raiz_dat, bg=CTE_FONDO)
barra_dat.pack(fill="x", padx=25, pady=8)

tk.Label(
    barra_dat,
    text="Seleccionar escenario:",
    bg=CTE_FONDO,
    fg=CTE_TEXTO,
    font=("Segoe UI", 10, "bold")
).pack(side="left", padx=(0, 12))


def boton_estilo(texto_dat, comando_dat, color_dat=CTE_ROSA):
    return tk.Button(
        barra_dat,
        text=texto_dat,
        command=comando_dat,
        bg=color_dat,
        fg=CTE_TEXTO,
        activebackground=CTE_LILA,
        activeforeground=CTE_TEXTO,
        font=("Segoe UI", 10, "bold"),
        relief="flat",
        padx=16,
        pady=8,
        cursor="hand2"
    )


contenido_dat = tk.Frame(raiz_dat, bg=CTE_FONDO)
contenido_dat.pack(fill="both", expand=True, padx=25, pady=10)

tarjetas_dat = tk.Frame(contenido_dat, bg=CTE_FONDO)
tarjetas_dat.pack(fill="x", pady=8)

valores_tarjetas_dat = {}

def crear_tarjeta(titulo_dat, clave_tarjeta_dat):
    tarjeta_dat = tk.Frame(
        tarjetas_dat,
        bg=CTE_BLANCO,
        highlightbackground=CTE_ROSA,
        highlightthickness=1
    )
    tarjeta_dat.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        tarjeta_dat,
        text=titulo_dat,
        bg=CTE_BLANCO,
        fg=CTE_MORADO,
        font=("Segoe UI", 10, "bold")
    ).pack(pady=(12, 4))

    valor_dat = tk.Label(
        tarjeta_dat,
        text="0",
        bg=CTE_BLANCO,
        fg=CTE_ROSA_OSCURO,
        font=("Segoe UI", 19, "bold")
    )
    valor_dat.pack(pady=(0, 12))

    valores_tarjetas_dat[clave_tarjeta_dat] = valor_dat


crear_tarjeta("INGRESO TOTAL", "total")
crear_tarjeta("PROMEDIO", "promedio")
crear_tarjeta("UNIDADES VENDIDAS", "unidades")
crear_tarjeta("PLATOS SOBRE PROMEDIO", "superiores")

graficos_dat = tk.Frame(contenido_dat, bg=CTE_FONDO)
graficos_dat.pack(fill="x", pady=12)

def crear_grafico(titulo_dat):
    marco_dat = tk.Frame(
        graficos_dat,
        bg=CTE_BLANCO,
        highlightbackground=CTE_ROSA,
        highlightthickness=1
    )
    marco_dat.pack(side="left", fill="both", expand=True, padx=5)

    tk.Label(
        marco_dat,
        text=titulo_dat,
        bg=CTE_BLANCO,
        fg=CTE_MORADO,
        font=("Segoe UI", 11, "bold")
    ).pack(pady=8)

    canvas_dat = tk.Canvas(
        marco_dat,
        bg=CTE_BLANCO,
        height=245,
        highlightthickness=0
    )
    canvas_dat.pack(fill="both", expand=True, padx=8, pady=5)

    return canvas_dat


grafico_ingresos_dat = crear_grafico("INGRESOS POR PLATO (S/)")
grafico_unidades_dat = crear_grafico("UNIDADES VENDIDAS")

def dibujar_barras(canvas_dat, datos_dat, campo_dat, color_dat, prefijo_dat=""):
    canvas_dat.delete("all")

    ancho_dat = canvas_dat.winfo_width()
    if ancho_dat < 100:
        ancho_dat = 520

    alto_dat = 245
    maximo_dat = max((p_dat[campo_dat] for p_dat in datos_dat), default=1)
    maximo_dat = max(maximo_dat, 1)

    for i_dat, p_dat in enumerate(datos_dat):
        y_dat = 12 + i_dat * 29

        nombre_dat = p_dat["nombre"]
        valor_dat = p_dat[campo_dat]

        canvas_dat.create_text(
            5, y_dat + 8,
            text=nombre_dat,
            anchor="w",
            fill=CTE_TEXTO,
            font=("Segoe UI", 8)
        )

        inicio_dat = 145
        fin_dat = ancho_dat - 55
        longitud_dat = (valor_dat / maximo_dat) * (fin_dat - inicio_dat)

        canvas_dat.create_rectangle(
            inicio_dat, y_dat,
            fin_dat, y_dat + 17,
            fill="#F5EAF1",
            outline=""
        )

        canvas_dat.create_rectangle(
            inicio_dat, y_dat,
            inicio_dat + longitud_dat, y_dat + 17,
            fill=color_dat,
            outline=""
        )

        canvas_dat.create_text(
            ancho_dat - 43, y_dat + 8,
            text=f"{prefijo_dat}{valor_dat}",
            anchor="w",
            fill=CTE_MORADO,
            font=("Segoe UI", 8, "bold")
        )


zona_inferior_dat = tk.Frame(contenido_dat, bg=CTE_FONDO)
zona_inferior_dat.pack(fill="both", expand=True, pady=8)

marco_tabla_dat = tk.Frame(
    zona_inferior_dat,
    bg=CTE_BLANCO,
    highlightbackground=CTE_ROSA,
    highlightthickness=1
)
marco_tabla_dat.pack(side="left", fill="both", expand=True, padx=(5, 8))

tk.Label(
    marco_tabla_dat,
    text="RANKING DE PLATOS",
    bg=CTE_BLANCO,
    fg=CTE_MORADO,
    font=("Segoe UI", 12, "bold")
).pack(pady=10)

columnas_dat = ("puesto", "plato", "precio", "unidades", "ingreso")

tabla_dat = ttk.Treeview(
    marco_tabla_dat,
    columns=columnas_dat,
    show="headings",
    height=8
)

tabla_dat.heading("puesto", text="Puesto")
tabla_dat.heading("plato", text="Plato")
tabla_dat.heading("precio", text="Precio")
tabla_dat.heading("unidades", text="Unidades")
tabla_dat.heading("ingreso", text="Ingreso")

tabla_dat.column("puesto", width=55, anchor="center")
tabla_dat.column("plato", width=155)
tabla_dat.column("precio", width=75, anchor="center")
tabla_dat.column("unidades", width=85, anchor="center")
tabla_dat.column("ingreso", width=90, anchor="center")

tabla_dat.pack(fill="both", expand=True, padx=10, pady=5)

marco_lateral_dat = tk.Frame(
    zona_inferior_dat,
    bg=CTE_BLANCO,
    highlightbackground=CTE_ROSA,
    highlightthickness=1,
    width=350
)
marco_lateral_dat.pack(side="right", fill="both", padx=5)
marco_lateral_dat.pack_propagate(False)

tk.Label(
    marco_lateral_dat,
    text="ANALISIS DEL ALGORITMO",
    bg=CTE_BLANCO,
    fg=CTE_MORADO,
    font=("Segoe UI", 11, "bold")
).pack(pady=(12, 8))

contadores_dat = tk.Label(
    marco_lateral_dat,
    text="",
    bg=CTE_BLANCO,
    fg=CTE_TEXTO,
    justify="left",
    font=("Segoe UI", 10),
    padx=15
)
contadores_dat.pack(anchor="w", pady=5)

tk.Label(
    marco_lateral_dat,
    text="BUSQUEDA SECUENCIAL",
    bg=CTE_BLANCO,
    fg=CTE_MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 5))

entrada_dat = tk.Entry(
    marco_lateral_dat,
    font=("Segoe UI", 10),
    bg=CTE_FONDO,
    fg=CTE_TEXTO,
    relief="flat"
)
entrada_dat.pack(fill="x", padx=15, ipady=7)

resultado_busqueda_dat = tk.Label(
    marco_lateral_dat,
    text="Escribe el nombre de un plato.",
    bg=CTE_BLANCO,
    fg=CTE_TEXTO,
    wraplength=300,
    justify="left",
    font=("Segoe UI", 9)
)
resultado_busqueda_dat.pack(fill="x", padx=15, pady=8)


def buscar_plato():
    nombre_dat = entrada_dat.get().strip().lower()

    if not nombre_dat:
        messagebox.showwarning("Busqueda", "Escribe un nombre.")
        return

    for i_dat, p_dat in enumerate(platos_originales_dat):
        if p_dat["nombre"].lower() == nombre_dat:
            resultado_busqueda_dat.config(
                text=f"Plato encontrado: {p_dat['nombre']}\n"
                     f"Puesto original: {i_dat + 1}\n"
                     f"Ingreso: S/ {p_dat['ingreso']}",
                fg=CTE_MORADO
            )
            return

    resultado_busqueda_dat.config(
        text="El plato no existe en la lista.",
        fg=CTE_ROSA_OSCURO
    )


tk.Button(
    marco_lateral_dat,
    text="BUSCAR PLATO",
    command=buscar_plato,
    bg=CTE_ROSA,
    fg=CTE_TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)


def buscar_menor():
    ordenados_dat = burbuja(platos_originales_dat)[0]

    for i_dat, p_dat in enumerate(ordenados_dat):
        if p_dat["ingreso"] < 250:
            resultado_busqueda_dat.config(
                text=f"Primer plato con ingreso menor a S/ 250:\n"
                     f"{p_dat['nombre']}\n"
                     f"Ingreso: S/ {p_dat['ingreso']}\n"
                     f"Puesto: {i_dat + 1}",
                fg=CTE_MORADO
            )
            return


tk.Button(
    marco_lateral_dat,
    text="BUSCAR INGRESO MENOR A S/ 250",
    command=buscar_menor,
    bg=CTE_LILA,
    fg=CTE_TEXTO,
    relief="flat",
    font=("Segoe UI", 9, "bold"),
    cursor="hand2"
).pack(fill="x", padx=15, pady=3, ipady=6)

tk.Label(
    marco_lateral_dat,
    text="INTERPRETACION",
    bg=CTE_BLANCO,
    fg=CTE_MORADO,
    font=("Segoe UI", 10, "bold")
).pack(pady=(12, 4))

interpretacion_dat = tk.Label(
    marco_lateral_dat,
    text="",
    bg=CTE_BLANCO,
    fg=CTE_TEXTO,
    font=("Segoe UI", 9),
    justify="left",
    wraplength=315,
    padx=12
)
interpretacion_dat.pack(fill="x", pady=5)


def actualizar(nombre_dat):
    global escenario_actual_dat, datos_actuales_dat, resultado_actual_dat

    escenario_actual_dat = nombre_dat

    if nombre_dat == "Original":
        datos_dat = [p_dat.copy() for p_dat in platos_originales_dat]
    else:
        datos_dat = [p_dat.copy() for p_dat in escenarios_dat[nombre_dat]]

    ordenados_dat, comp_dat, inter_dat, pasadas_dat, historial_dat = burbuja(datos_dat)

    datos_actuales_dat = ordenados_dat
    resultado_actual_dat = (comp_dat, inter_dat, pasadas_dat)

    total_dat = sum(p_dat["ingreso"] for p_dat in platos_originales_dat)
    promedio_dat = total_dat / len(platos_originales_dat)
    unidades_dat = sum(p_dat["unidades"] for p_dat in platos_originales_dat)

    superiores_dat = sum(
        1 for p_dat in platos_originales_dat
        if p_dat["ingreso"] > promedio_dat
    )

    valores_tarjetas_dat["total"].config(text=f"S/ {total_dat}")
    valores_tarjetas_dat["promedio"].config(text=f"S/ {promedio_dat:.2f}")
    valores_tarjetas_dat["unidades"].config(text=str(unidades_dat))
    valores_tarjetas_dat["superiores"].config(text=str(superiores_dat))

    for item_dat in tabla_dat.get_children():
        tabla_dat.delete(item_dat)

    for i_dat, p_dat in enumerate(ordenados_dat):
        tabla_dat.insert(
            "",
            "end",
            values=(
                i_dat + 1,
                p_dat["nombre"],
                f"S/ {p_dat['precio']}",
                p_dat["unidades"],
                f"S/ {p_dat['ingreso']}"
            )
        )

    dibujar_barras(
        grafico_ingresos_dat,
        ordenados_dat,
        "ingreso",
        CTE_ROSA_OSCURO,
        "S/"
    )

    dibujar_barras(
        grafico_unidades_dat,
        ordenados_dat,
        "unidades",
        CTE_MORADO
    )

    contadores_dat.config(
        text=f"Escenario: {nombre_dat}\n\n"
             f"Comparaciones: {comp_dat}\n"
             f"Intercambios: {inter_dat}\n"
             f"Pasadas: {pasadas_dat}\n\n"
             f"Orden: mayor a menor\n"
             f"Criterio: ingreso y unidades"
    )

    if nombre_dat == "Original":
        texto_dat = (
            "Se necesitan intercambios para ordenar los platos. "
            "El algoritmo organiza los ingresos de mayor a menor."
        )
    elif nombre_dat == "Mejor caso":
        texto_dat = (
            "Los platos ya están ordenados. La bandera detecta "
            "que no existen cambios y detiene el algoritmo "
            "en la primera pasada."
        )
    else:
        texto_dat = (
            "Los platos están invertidos. El algoritmo necesita "
            "el máximo número de comparaciones e intercambios "
            "para recuperar el orden."
        )

    interpretacion_dat.config(text=texto_dat)

    entrada_dat.delete(0, tk.END)
    resultado_busqueda_dat.config(
        text="Escribe el nombre de un plato.",
        fg=CTE_TEXTO
    )


boton_estilo(
    "Original",
    lambda: actualizar("Original")
).pack(side="left", padx=4)

boton_estilo(
    "Mejor caso",
    lambda: actualizar("Mejor caso"),
    CTE_LILA
).pack(side="left", padx=4)

boton_estilo(
    "Peor caso",
    lambda: actualizar("Peor caso"),
    "#E9B6C9"
).pack(side="left", padx=4)

pie_dat = tk.Label(
    raiz_dat,
    text="MENU STUDIO  |  Algoritmos de ordenamiento  |  Burbuja con bandera",
    bg=CTE_FONDO,
    fg=CTE_MORADO,
    font=("Segoe UI", 9, "italic")
)
pie_dat.pack(pady=10)

actualizar("Original")

raiz_dat.after(
    200,
    lambda: actualizar(escenario_actual_dat)
)

raiz_dat.mainloop()
