
import tkinter as tk
from tkinter import ttk, messagebox

# =====================================================
# CONFIGURACION GENERAL
# =====================================================

CTE_FONDO = "#FFF5FA"
CTE_BLANCO = "#FFFFFF"
CTE_ROSA = "#D98CB5"
CTE_ROSA_OSCURO = "#B96794"
CTE_LILA = "#C7A9D8"
CTE_LILA_CLARO = "#F0E5F3"
CTE_TEXTO = "#754A68"
CTE_GRIS = "#A58C9D"
CTE_VERDE = "#A8C9B5"

raiz_dat = tk.Tk()
raiz_dat.title("Sort Studio | Laboratorio de Ordenamiento")
raiz_dat.geometry("1150x780")
raiz_dat.minsize(950, 680)
raiz_dat.configure(bg=CTE_FONDO)

datos_dat = []
pasos_dat = None
ejecutando_dat = False
velocidad_dat = 600
after_id_dat = None

ultimo_arreglo_dat = []
ultimos_activos_dat = ()

# =====================================================
# FUNCIONES GENERALES
# =====================================================

def formato(a_dat):
    return "[" + ", ".join(map(str, a_dat)) + "]"


def evento(mensaje_dat, a_dat, activos_dat=()):
    yield mensaje_dat, a_dat.copy(), activos_dat


def escribir(mensaje_dat):
    consola_dat.config(state="normal")
    consola_dat.insert("end", mensaje_dat + "\n")
    consola_dat.see("end")
    consola_dat.config(state="disabled")


def limpiar_consola():
    consola_dat.config(state="normal")
    consola_dat.delete("1.0", "end")
    consola_dat.config(state="disabled")


def cancelar_evento():
    global after_id_dat

    if after_id_dat is not None:
        raiz_dat.after_cancel(after_id_dat)
        after_id_dat = None


# =====================================================
# 1. METODO DE SELECCION
# =====================================================

def seleccion(a_dat):
    n_dat = len(a_dat)

    for i_dat in range(n_dat - 1):
        m_dat = i_dat

        yield from evento(
            f"\nPASADA {i_dat+1}: i = {i_dat}. "
            f"Menor inicial = {a_dat[m_dat]}",
            a_dat, (m_dat,)
        )

        for j_dat in range(i_dat + 1, n_dat):

            mensaje_dat = (
                f"j = {j_dat}: datos[{j_dat}] = {a_dat[j_dat]} "
                f"< datos[{m_dat}] = {a_dat[m_dat]}?"
            )

            if a_dat[j_dat] < a_dat[m_dat]:
                m_dat = j_dat
                mensaje_dat += f" SI. Nuevo menor = {a_dat[m_dat]}, posicion {m_dat}"
            else:
                mensaje_dat += " NO."

            yield from evento(mensaje_dat, a_dat, (j_dat, m_dat))

        if m_dat != i_dat:
            a_dat[i_dat], a_dat[m_dat] = a_dat[m_dat], a_dat[i_dat]

            yield from evento(
                f"Intercambio: datos[{i_dat}] <-> datos[{m_dat}]",
                a_dat, (i_dat, m_dat)
            )
        else:
            yield from evento(
                "El menor ya esta en su posicion. No hay intercambio.",
                a_dat, (i_dat,)
            )

        yield from evento(
            "Resultado de la pasada: " + formato(a_dat), a_dat
        )


# =====================================================
# 2. METODO BURBUJA
# =====================================================

def burbuja(a_dat):
    n_dat = len(a_dat)

    for i_dat in range(n_dat - 1):
        cambio_dat = False

        yield from evento(
            f"\nPASADA {i_dat+1}: j varia de 0 a {n_dat-2-i_dat}",
            a_dat
        )

        for j_dat in range(n_dat - 1 - i_dat):

            mensaje_dat = (
                f"j = {j_dat}: datos[{j_dat}] = {a_dat[j_dat]} "
                f"> datos[{j_dat+1}] = {a_dat[j_dat+1]}?"
            )

            if a_dat[j_dat] > a_dat[j_dat+1]:
                a_dat[j_dat], a_dat[j_dat+1] = a_dat[j_dat+1], a_dat[j_dat]
                cambio_dat = True

                mensaje_dat += (
                    " SI. Intercambio -> " + formato(a_dat)
                )
            else:
                mensaje_dat += " NO. No se intercambia."

            yield from evento(mensaje_dat, a_dat, (j_dat, j_dat+1))

        yield from evento(
            "Resultado de la pasada: " + formato(a_dat), a_dat
        )

        if not cambio_dat:
            yield from evento(
                "No hubo intercambios. El arreglo ya esta ordenado.",
                a_dat
            )
            break


# =====================================================
# 3. METODO DE INSERCION
# =====================================================

def insercion(a_dat):
    n_dat = len(a_dat)

    for i_dat in range(1, n_dat):
        temp_dat = a_dat[i_dat]
        j_dat = i_dat

        yield from evento(
            f"\nPASADA {i_dat}: temp = {temp_dat}, posicion = {i_dat}",
            a_dat, (i_dat,)
        )

        while j_dat > 0:

            mensaje_dat = (
                f"datos[{j_dat-1}] = {a_dat[j_dat-1]} > temp = {temp_dat}?"
            )

            if a_dat[j_dat-1] > temp_dat:
                mensaje_dat += f" SI. Desplaza {a_dat[j_dat-1]} a la derecha."

                a_dat[j_dat] = a_dat[j_dat-1]

                yield from evento(
                    mensaje_dat, a_dat, (j_dat-1, j_dat)
                )

                j_dat -= 1

                yield from evento(
                    "Estado actual: " + formato(a_dat), a_dat
                )

            else:
                mensaje_dat += " NO. Se detiene el desplazamiento."

                yield from evento(
                    mensaje_dat, a_dat, (j_dat-1,)
                )
                break

        a_dat[j_dat] = temp_dat

        yield from evento(
            f"Se inserta {temp_dat} en la posicion {j_dat}",
            a_dat, (j_dat,)
        )

        yield from evento(
            "Resultado: " + formato(a_dat), a_dat
        )


# =====================================================
# 4. METODO SHELL SORT
# =====================================================

def shell(a_dat):
    n_dat = len(a_dat)
    gap_dat = n_dat // 2
    pasada_dat = 1

    while gap_dat > 0:

        yield from evento(
            f"\nPASADA {pasada_dat}: INCREMENTO (GAP) = {gap_dat}",
            a_dat
        )

        for i_dat in range(gap_dat, n_dat):

            temp_dat = a_dat[i_dat]
            j_dat = i_dat

            yield from evento(
                f"\ni = {i_dat}, temp = {temp_dat}",
                a_dat, (i_dat,)
            )

            while j_dat >= gap_dat:

                indice_dat = j_dat - gap_dat

                mensaje_dat = (
                    f"datos[{indice_dat}] = {a_dat[indice_dat]} "
                    f"> temp = {temp_dat}?"
                )

                if a_dat[indice_dat] > temp_dat:

                    mensaje_dat += (
                        f" SI. Desplaza {a_dat[indice_dat]} "
                        f"a la posicion {j_dat}."
                    )

                    a_dat[j_dat] = a_dat[indice_dat]

                    yield from evento(
                        mensaje_dat, a_dat, (indice_dat, j_dat)
                    )

                    j_dat -= gap_dat

                    yield from evento(
                        "Estado actual: " + formato(a_dat), a_dat
                    )

                else:
                    mensaje_dat += " NO."
                    yield from evento(
                        mensaje_dat, a_dat, (indice_dat,)
                    )
                    break

            a_dat[j_dat] = temp_dat

            yield from evento(
                f"Se inserta {temp_dat} en la posicion {j_dat}",
                a_dat, (j_dat,)
            )

        yield from evento(
            f"Resultado de la pasada {pasada_dat}: {formato(a_dat)}",
            a_dat
        )

        gap_dat //= 2
        pasada_dat += 1


# =====================================================
# 5. METODO QUICK SORT
# =====================================================

def particion(a_dat, inicio_dat, fin_dat):

    pivote_dat = a_dat[fin_dat]
    i_dat = inicio_dat - 1

    yield from evento(
        f"\nPARTICION [{inicio_dat}...{fin_dat}]",
        a_dat
    )

    yield from evento(
        f"Pivote = datos[{fin_dat}] = {pivote_dat}",
        a_dat, (fin_dat,)
    )

    for j_dat in range(inicio_dat, fin_dat):

        mensaje_dat = (
            f"j = {j_dat}: datos[{j_dat}] = {a_dat[j_dat]} "
            f"<= pivote ({pivote_dat})?"
        )

        if a_dat[j_dat] <= pivote_dat:

            i_dat += 1

            if i_dat != j_dat:
                a_dat[i_dat], a_dat[j_dat] = a_dat[j_dat], a_dat[i_dat]
                mensaje_dat += (
                    f" SI. i = {i_dat}. Intercambio."
                )
            else:
                mensaje_dat += (
                    f" SI. i = {i_dat}. Sin intercambio."
                )

        else:
            mensaje_dat += " NO."

        yield from evento(
            mensaje_dat, a_dat, (j_dat, i_dat, fin_dat)
        )

    p_dat = i_dat + 1

    yield from evento(
        f"P = i + 1 = {i_dat} + 1 = {p_dat}",
        a_dat, (p_dat,)
    )

    a_dat[p_dat], a_dat[fin_dat] = a_dat[fin_dat], a_dat[p_dat]

    yield from evento(
        f"Intercambio final: datos[{p_dat}] <-> datos[{fin_dat}]",
        a_dat, (p_dat, fin_dat)
    )

    yield from evento(
        "Resultado de la particion: " + formato(a_dat),
        a_dat, (p_dat,)
    )

    return p_dat


def quickSort(a_dat, inicio_dat, fin_dat):

    if inicio_dat < fin_dat:

        p_dat = yield from particion(a_dat, inicio_dat, fin_dat)

        yield from evento(
            f"\nSubarreglo izquierdo: [{inicio_dat}...{p_dat-1}]",
            a_dat
        )

        yield from quickSort(a_dat, inicio_dat, p_dat - 1)

        yield from evento(
            f"\nSubarreglo derecho: [{p_dat+1}...{fin_dat}]",
            a_dat
        )

        yield from quickSort(a_dat, p_dat + 1, fin_dat)


# =====================================================
# VISUALIZACION DE BARRAS
# =====================================================

def dibujar_barras(a_dat, activos_dat=()):

    lienzo_dat.delete("all")

    if not a_dat:
        return

    ancho_dat = lienzo_dat.winfo_width()
    alto_dat = lienzo_dat.winfo_height()

    if ancho_dat < 100:
        ancho_dat = 600

    if alto_dat < 100:
        alto_dat = 250

    maximo_dat = max(abs(x_dat) for x_dat in a_dat) or 1

    espacio_dat = ancho_dat / len(a_dat)
    centro_dat = alto_dat * 0.68

    margen_dat = 30
    altura_maxima_dat = alto_dat * 0.53

    # Linea de referencia

    lienzo_dat.create_line(
        0, centro_dat, ancho_dat, centro_dat,
        fill="#E9D8E8",
        width=2
    )

    for i_dat, valor_dat in enumerate(a_dat):

        x1_dat = i_dat * espacio_dat + 5
        x2_dat = (i_dat + 1) * espacio_dat - 5

        altura_dat = (
            abs(valor_dat) / maximo_dat * altura_maxima_dat
        )

        if valor_dat >= 0:
            y1_dat = centro_dat - altura_dat
            y2_dat = centro_dat
        else:
            y1_dat = centro_dat
            y2_dat = centro_dat + altura_dat

        color_dat = CTE_ROSA if i_dat in activos_dat else CTE_LILA

        lienzo_dat.create_rectangle(
            x1_dat, y1_dat, x2_dat, y2_dat,
            fill=color_dat,
            outline=""
        )

        # Valor de la barra

        lienzo_dat.create_text(
            (x1_dat+x2_dat)/2,
            y1_dat - 12 if valor_dat >= 0 else y2_dat + 12,
            text=str(valor_dat),
            fill=CTE_TEXTO,
            font=("Arial", 10, "bold")
        )

        # Indice

        lienzo_dat.create_text(
            (x1_dat+x2_dat)/2,
            alto_dat - 15,
            text=str(i_dat),
            fill=CTE_GRIS,
            font=("Arial", 9)
        )

    lienzo_dat.create_text(
        10, 10,
        text="INDICES",
        anchor="nw",
        fill=CTE_GRIS,
        font=("Arial", 8, "bold")
    )


# =====================================================
# CONTROL DE LA ANIMACION
# =====================================================

def siguiente():

    global ejecutando_dat, after_id_dat
    global ultimo_arreglo_dat, ultimos_activos_dat

    after_id_dat = None

    if not ejecutando_dat:
        return

    try:

        mensaje_dat, arreglo_dat, activos_dat = next(pasos_dat)

        escribir(mensaje_dat)

        ultimo_arreglo_dat = arreglo_dat.copy()
        ultimos_activos_dat = activos_dat

        dibujar_barras(arreglo_dat, activos_dat)

        after_id_dat = raiz_dat.after(
            velocidad_dat,
            siguiente
        )

    except StopIteration:

        ejecutando_dat = False

        ultimo_arreglo_dat = datos_dat.copy()
        ultimos_activos_dat = ()

        escribir("\n" + "=" * 45)
        escribir("ORDENAMIENTO COMPLETADO")
        escribir("=" * 45)

        escribir(
            "Resultado final: " + formato(datos_dat)
        )

        dibujar_barras(datos_dat)

        estado_dat.config(
            text="ORDENAMIENTO FINALIZADO",
            fg=CTE_VERDE
        )


# =====================================================
# INICIAR ORDENAMIENTO
# =====================================================

def iniciar():

    global datos_dat, pasos_dat, ejecutando_dat
    global ultimo_arreglo_dat, ultimos_activos_dat

    if ejecutando_dat:
        return

    cancelar_evento()

    try:

        texto_dat = entrada_dat.get().strip()

        if not texto_dat:
            raise ValueError

        valores_dat = [
            x_dat.strip()
            for x_dat in texto_dat.split(",")
        ]

        if any(not x_dat for x_dat in valores_dat):
            raise ValueError

        datos_dat = [int(x_dat) for x_dat in valores_dat]

        if len(datos_dat) > 100:
            messagebox.showerror(
                "Limite excedido",
                "El maximo permitido es de 100 numeros."
            )
            return

    except ValueError:

        messagebox.showerror(
            "Error de entrada",
            "Ingresa numeros enteros separados por comas."
        )
        return

    limpiar_consola()

    ultimo_arreglo_dat = datos_dat.copy()
    ultimos_activos_dat = ()

    escribir("=" * 45)
    escribir("          PRUEBA DE ESCRITORIO")
    escribir("=" * 45)

    escribir("\nDATOS GENERALES:")

    escribir(
        "Cantidad de elementos: " + str(len(datos_dat))
    )

    escribir(
        "Indices: " + ", ".join(
            f"datos[{i_dat}] = {x_dat}"
            for i_dat, x_dat in enumerate(datos_dat)
        )
    )

    escribir(
        "\nArreglo inicial: " + formato(datos_dat)
    )

    metodo_dat = opcion_dat.get()

    if metodo_dat == "Seleccion":
        pasos_dat = seleccion(datos_dat)

    elif metodo_dat == "Burbuja":
        pasos_dat = burbuja(datos_dat)

    elif metodo_dat == "Insercion":
        pasos_dat = insercion(datos_dat)

    elif metodo_dat == "Shell":
        pasos_dat = shell(datos_dat)

    elif metodo_dat == "Quick Sort":
        pasos_dat = quickSort(
            datos_dat, 0, len(datos_dat) - 1
        )

    ejecutando_dat = True

    estado_dat.config(
        text="ORDENAMIENTO EN EJECUCION",
        fg=CTE_ROSA_OSCURO
    )

    siguiente()


# =====================================================
# DETENER ORDENAMIENTO
# =====================================================

def detener():

    global ejecutando_dat

    if ejecutando_dat:

        ejecutando_dat = False
        cancelar_evento()

        escribir("\nPROCESO DETENIDO.")

        estado_dat.config(
            text="PROCESO DETENIDO",
            fg=CTE_ROSA_OSCURO
        )


# =====================================================
# REINICIAR
# =====================================================

def reiniciar():

    global ejecutando_dat, pasos_dat
    global datos_dat, ultimo_arreglo_dat, ultimos_activos_dat

    ejecutando_dat = False

    cancelar_evento()

    pasos_dat = None
    datos_dat = []

    ultimo_arreglo_dat = []
    ultimos_activos_dat = ()

    limpiar_consola()

    dibujar_barras([])

    escribir(
        "Ingresa los datos y selecciona un metodo."
    )

    estado_dat.config(
        text="ESPERANDO DATOS",
        fg=CTE_GRIS
    )


# =====================================================
# VELOCIDAD
# =====================================================

def cambiar_velocidad(valor_dat):

    global velocidad_dat

    velocidad_dat = int(float(valor_dat))


# =====================================================
# INTERFAZ GRAFICA
# =====================================================

# ESTILOS

estilo_dat = ttk.Style()

estilo_dat.theme_use("clam")

estilo_dat.configure(
    "TRadiobutton",
    background=CTE_BLANCO,
    foreground=CTE_TEXTO,
    font=("Arial", 10),
    padding=5
)

estilo_dat.map(
    "TRadiobutton",
    foreground=[("selected", CTE_ROSA_OSCURO)],
    background=[("active", CTE_LILA_CLARO)]
)

# ENCABEZADO

encabezado_dat = tk.Frame(
    raiz_dat,
    bg=CTE_FONDO
)

encabezado_dat.pack(
    fill="x",
    pady=(18, 12)
)

tk.Label(
    encabezado_dat,
    text="SORT STUDIO",
    bg=CTE_FONDO,
    fg=CTE_ROSA_OSCURO,
    font=("Georgia", 27, "bold")
).pack()

tk.Label(
    encabezado_dat,
    text="Laboratorio de algoritmos de ordenamiento",
    bg=CTE_FONDO,
    fg=CTE_TEXTO,
    font=("Arial", 10)
).pack(pady=3)


# PANEL PRINCIPAL

principal_dat = tk.Frame(
    raiz_dat,
    bg=CTE_FONDO
)

principal_dat.pack(
    fill="both",
    expand=True,
    padx=20,
    pady=(0, 15)
)


# =====================================================
# MENU LATERAL
# =====================================================

izquierda_dat = tk.Frame(
    principal_dat,
    bg=CTE_BLANCO,
    padx=18,
    pady=16,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

izquierda_dat.pack(
    side="left",
    fill="y",
    padx=(0, 15)
)

tk.Label(
    izquierda_dat,
    text="METODOS",
    bg=CTE_BLANCO,
    fg=CTE_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(anchor="w", pady=(5, 12))


opcion_dat = tk.StringVar(value="Seleccion")

for nombre_dat in [
    "Seleccion",
    "Burbuja",
    "Insercion",
    "Shell",
    "Quick Sort"
]:

    ttk.Radiobutton(
        izquierda_dat,
        text=nombre_dat,
        variable=opcion_dat,
        value=nombre_dat
    ).pack(anchor="w", pady=4)


# ENTRADA DE DATOS

tk.Label(
    izquierda_dat,
    text="INGRESA TUS DATOS",
    bg=CTE_BLANCO,
    fg=CTE_ROSA_OSCURO,
    font=("Arial", 10, "bold")
).pack(
    anchor="w",
    pady=(25, 7)
)

entrada_dat = tk.Entry(
    izquierda_dat,
    width=24,
    font=("Arial", 11),
    bg=CTE_FONDO,
    fg=CTE_TEXTO,
    relief="flat",
    insertbackground=CTE_ROSA_OSCURO
)

entrada_dat.pack(
    pady=5,
    ipady=8
)

entrada_dat.insert(
    0,
    "64, 25, 12, 22, 11"
)

tk.Label(
    izquierda_dat,
    text="Separados por comas",
    bg=CTE_BLANCO,
    fg=CTE_GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# BOTONES

def crear_boton(texto_dat, color_dat, comando_dat, fg=CTE_BLANCO):

    return tk.Button(
        izquierda_dat,
        text=texto_dat,
        bg=color_dat,
        fg=fg,
        activebackground=color_dat,
        activeforeground=CTE_BLANCO,
        relief="flat",
        bd=0,
        cursor="hand2",
        font=("Arial", 9, "bold"),
        command=comando_dat,
        pady=10
    )


crear_boton(
    "INICIAR ORDENAMIENTO",
    CTE_ROSA,
    iniciar
).pack(
    fill="x",
    pady=(22, 7)
)

crear_boton(
    "DETENER",
    CTE_LILA,
    detener
).pack(
    fill="x",
    pady=5
)

crear_boton(
    "REINICIAR",
    "#E9D8E8",
    reiniciar,
    CTE_TEXTO
).pack(
    fill="x",
    pady=5
)


# CONTROL DE VELOCIDAD

tk.Label(
    izquierda_dat,
    text="VELOCIDAD DE ANIMACION",
    bg=CTE_BLANCO,
    fg=CTE_ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 8)
)

escala_dat = ttk.Scale(
    izquierda_dat,
    from_=100,
    to=1500,
    orient="horizontal",
    command=cambiar_velocidad
)

escala_dat.set(600)

escala_dat.pack(
    fill="x",
    pady=5
)

tk.Label(
    izquierda_dat,
    text="Rapida                    Lenta",
    bg=CTE_BLANCO,
    fg=CTE_GRIS,
    font=("Arial", 8)
).pack(anchor="w")


# ESTADO

tk.Label(
    izquierda_dat,
    text="ESTADO DEL PROCESO",
    bg=CTE_BLANCO,
    fg=CTE_ROSA_OSCURO,
    font=("Arial", 9, "bold")
).pack(
    anchor="w",
    pady=(27, 7)
)

estado_dat = tk.Label(
    izquierda_dat,
    text="ESPERANDO DATOS",
    bg=CTE_BLANCO,
    fg=CTE_GRIS,
    font=("Arial", 8, "bold")
)

estado_dat.pack(anchor="w")


# PANEL DERECHO

derecha_dat = tk.Frame(
    principal_dat,
    bg=CTE_FONDO
)

derecha_dat.pack(
    side="right",
    fill="both",
    expand=True
)


# VISUALIZACION

tk.Label(
    derecha_dat,
    text="VISUALIZACION EN BARRAS",
    bg=CTE_FONDO,
    fg=CTE_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(0, 8)
)


marco_grafico_dat = tk.Frame(
    derecha_dat,
    bg=CTE_BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

marco_grafico_dat.pack(
    fill="x"
)

lienzo_dat = tk.Canvas(
    marco_grafico_dat,
    bg=CTE_BLANCO,
    height=270,
    highlightthickness=0
)

lienzo_dat.pack(
    fill="both",
    expand=True,
    padx=8,
    pady=8
)


# PRUEBA DE ESCRITORIO

tk.Label(
    derecha_dat,
    text="PRUEBA DE ESCRITORIO",
    bg=CTE_FONDO,
    fg=CTE_ROSA_OSCURO,
    font=("Arial", 12, "bold")
).pack(
    anchor="w",
    pady=(15, 8)
)


marco_consola_dat = tk.Frame(
    derecha_dat,
    bg=CTE_BLANCO,
    highlightbackground="#F0DFEA",
    highlightthickness=1
)

marco_consola_dat.pack(
    fill="both",
    expand=True
)

consola_dat = tk.Text(
    marco_consola_dat,
    bg=CTE_BLANCO,
    fg=CTE_TEXTO,
    font=("Consolas", 10),
    relief="flat",
    wrap="word",
    padx=12,
    pady=12,
    spacing1=3,
    spacing3=3,
    state="disabled"
)

barra_scroll_dat = ttk.Scrollbar(
    marco_consola_dat,
    orient="vertical",
    command=consola_dat.yview
)

consola_dat.configure(
    yscrollcommand=barra_scroll_dat.set
)

barra_scroll_dat.pack(
    side="right",
    fill="y"
)

consola_dat.pack(
    side="left",
    fill="both",
    expand=True
)


# REDIBUJAR AL CAMBIAR EL TAMANO DE VENTANA

def redibujar(event_dat):

    if ultimo_arreglo_dat:
        dibujar_barras(
            ultimo_arreglo_dat,
            ultimos_activos_dat
        )


lienzo_dat.bind(
    "<Configure>",
    redibujar
)


# MENSAJE INICIAL

escribir(
    "Ingresa los datos y selecciona un metodo."
)

raiz_dat.after(
    200,
    lambda: dibujar_barras([])
)

# INICIAR APLICACION

raiz_dat.mainloop()

