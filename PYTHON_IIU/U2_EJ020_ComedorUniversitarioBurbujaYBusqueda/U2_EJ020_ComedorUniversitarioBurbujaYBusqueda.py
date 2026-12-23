import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import csv
import random
import statistics
import difflib
from datetime import datetime

# Datos iniciales de ejemplo (puedes agregar, editar o borrar platos en vivo)
CTE_PLATOS_INICIALES = [
    ["Ceviche Clásico", 28.0, 12],   # Ingreso: 336.0
    ["Lomo Saltado", 26.0, 10],      # Ingreso: 260.0
    ["Ají de Gallina", 20.0, 12],    # Ingreso: 240.0
    ["Arroz con Pollo", 15.0, 15],   # Ingreso: 225.0
    ["Causa Rellena", 12.0, 14],     # Ingreso: 168.0
    ["Anticuchos", 22.0, 8],         # Ingreso: 176.0
]

CTE_POOL_PLATOS = [
    "Ceviche Clásico", "Lomo Saltado", "Ají de Gallina", "Arroz con Pollo",
    "Causa Rellena", "Anticuchos", "Rocoto Relleno", "Pachamanca", "Trucha Frita",
    "Chairo Puneño", "Cuy Chactado", "Tallarín Saltado", "Papa a la Huancaína",
    "Sopa Wantán", "Pollo a la Brasa", "Tacu Tacu", "Cau Cau", "Parihuela",
]

CTE_UMBRAL_DEFECTO = 250.0


# ==============================================================================
# ALGORITMOS: BURBUJA CON BANDERA (2 CRITERIOS) Y BÚSQUEDA SECUENCIAL
# ==============================================================================
def burbuja_bandera_dos_criterios(platos_dat, frames_dat=None):
    """
    Ordena de MAYOR a MENOR usando dos criterios:
      Criterio 1: Ingreso total (índice 3), descendente.
      Criterio 2: Unidades vendidas (índice 2), descendente (desempate).
    Si 'frames' es una lista, guarda cada comparación para animarla/explicarla:
      (copia_del_arreglo, j, hubo_intercambio, numero_de_pasada)
    Retorna: (lista_ordenada, comparaciones, intercambios, pasadas)
    """
    arr_dat = [fila_dat[:] for fila_dat in platos_dat]
    n = len(arr_dat)
    comparaciones_dat = 0
    intercambios_dat = 0
    pasadas_dat = 0

    if frames_dat is not None:
        frames_dat.append(([f_dat[:] for f_dat in arr_dat], None, False, 0))

    for i_dat in range(n - 1):
        bandera_cambio_dat = False
        pasadas_dat += 1
        for j_dat in range(n - 1 - i_dat):
            comparaciones_dat += 1
            actual_dat = (arr_dat[j_dat][3], arr_dat[j_dat][2])
            siguiente_dat = (arr_dat[j_dat + 1][3], arr_dat[j_dat + 1][2])
            cambio_dat = actual_dat < siguiente_dat

            if cambio_dat:
                arr_dat[j_dat], arr_dat[j_dat + 1] = arr_dat[j_dat + 1], arr_dat[j_dat]
                intercambios_dat += 1
                bandera_cambio_dat = True

            if frames_dat is not None:
                frames_dat.append(([f_dat[:] for f_dat in arr_dat], j_dat, cambio_dat, pasadas_dat))

        if not bandera_cambio_dat:
            break

    return arr_dat, comparaciones_dat, intercambios_dat, pasadas_dat


def busqueda_secuencial_nombre(ranking_dat, nombre_buscado_dat):
    """Retorna: (puesto_1_based_o_None, plato_o_None, pasos_recorridos)"""
    objetivo_dat = nombre_buscado_dat.strip().lower()
    pasos_dat = 0
    for idx_dat, plato_dat in enumerate(ranking_dat):
        pasos_dat += 1
        if plato_dat[0].strip().lower() == objetivo_dat:
            return idx_dat + 1, plato_dat, pasos_dat
    return None, None, pasos_dat


def busqueda_secuencial_primer_menor_umbral(ranking_dat, umbral_dat=250.0):
    """Primer plato del ranking con ingreso < umbral. Retorna (puesto, plato, pasos)"""
    pasos_dat = 0
    for idx_dat, plato_dat in enumerate(ranking_dat):
        pasos_dat += 1
        if plato_dat[3] < umbral_dat:
            return idx_dat + 1, plato_dat, pasos_dat
    return None, None, pasos_dat


def busqueda_secuencial_todos_menor_umbral(ranking_dat, umbral_dat=250.0):
    """Todos los platos con ingreso < umbral. Retorna (lista_de_(puesto, plato), pasos)"""
    encontrados_dat = []
    pasos_dat = 0
    for idx_dat, plato_dat in enumerate(ranking_dat):
        pasos_dat += 1
        if plato_dat[3] < umbral_dat:
            encontrados_dat.append((idx_dat + 1, plato_dat))
    return encontrados_dat, pasos_dat


# ==============================================================================
# TOOLTIP SENCILLO
# ==============================================================================
class Tooltip:
    def __init__(self, widget_dat, texto_dat):
        self.widget = widget_dat
        self.texto = texto_dat
        self.tip = None
        widget_dat.bind("<Enter>", self.mostrar, add="+")
        widget_dat.bind("<Leave>", self.ocultar, add="+")

    def mostrar(self, _=None):
        if self.tip:
            return
        x_dat = self.widget.winfo_rootx() + 10
        y_dat = self.widget.winfo_rooty() + self.widget.winfo_height() + 4
        self.tip = tk.Toplevel(self.widget)
        self.tip.wm_overrideredirect(True)
        self.tip.wm_geometry(f"+{x_dat}+{y_dat}")
        tk.Label(self.tip, text=self.texto, bg="#FDE68A", fg="#1E1B4B",
                 font=("Segoe UI", 8), padx=6, pady=2, relief="solid", bd=1).pack()

    def ocultar(self, _=None):
        if self.tip:
            self.tip.destroy()
            self.tip = None


# ==============================================================================
# INTERFAZ GRÁFICA DINÁMICA (TONOS AZULES Y MORADOS)
# ==============================================================================
class AppRankingPlatosDinamico:
    def __init__(self, root_dat):
        self.root = root_dat
        self.root.title("Ranking de Platos Dinámico PRO - Burbuja con Bandera & Búsqueda")
        self.root.geometry("1300x840")
        self.root.minsize(1100, 740)

        # Paleta Azul y Morado
        self.c_bg = "#0E0B24"
        self.c_panel = "#1A153E"
        self.c_card = "#251E54"
        self.c_header = "#3B0764"
        self.c_btn_morado = "#7C3AED"
        self.c_btn_azul = "#2563EB"
        self.c_btn_rosa = "#DB2777"
        self.c_btn_gris = "#4338CA"
        self.c_lavanda = "#C4B5FD"
        self.c_celeste = "#7DD3FC"
        self.c_texto = "#F8FAFC"

        self.platos_base = [fila_dat[:] for fila_dat in CTE_PLATOS_INICIALES]
        self.historial = []            # pila para deshacer
        self.resaltados = set()        # puestos resaltados
        self.umbral_actual = CTE_UMBRAL_DEFECTO
        self.frames = []
        self.original = []
        self.anim_data = None
        self.anim_hl = None
        self.anim_job = None
        self.anim_i = 0
        self.animando = False
        self.barras = []
        self.reporte_plano = ""

        self.var_umbral = tk.StringVar(value="250")
        self.var_filtro = tk.StringVar()
        self.var_metrica = tk.StringVar(value="ingreso")
        self.var_vel = tk.IntVar(value=450)

        self.construir_menu()
        self.construir_ui()
        self.configurar_atajos()
        self.recalcular_todo()
        self.actualizar_reloj()
        self.status("Listo ✨ Agrega platos, ordena y busca. (Ayuda → Atajos de teclado)")

    # ------------------------------------------------------------------ utilidades UI
    def boton(self, parent_dat, texto_dat, color_dat, comando_dat, tip_dat=None, **kw_dat):
        b_dat = tk.Button(parent_dat, text=texto_dat, bg=color_dat, fg="white", activebackground=self.c_lavanda,
                      activeforeground="#1E1B4B", font=("Segoe UI", 9, "bold"), relief="flat",
                      padx=kw_dat.pop("padx", 10), pady=kw_dat.pop("pady", 4), cursor="hand2",
                      command=comando_dat, **kw_dat)
        if tip_dat:
            Tooltip(b_dat, tip_dat)
        return b_dat

    def status(self, texto_dat):
        self.lbl_status.config(text=texto_dat)

    def actualizar_reloj(self):
        self.lbl_reloj.config(text=datetime.now().strftime("📅 %d/%m/%Y  🕒 %H:%M:%S"))
        self.root.after(1000, self.actualizar_reloj)

    def crear_texto(self, parent_dat):
        marco_dat = tk.Frame(parent_dat, bg=self.c_card)
        sb_dat = tk.Scrollbar(marco_dat)
        sb_dat.pack(side="right", fill="y")
        txt_dat = tk.Text(marco_dat, bg=self.c_card, fg=self.c_texto, font=("Segoe UI", 9.5), wrap="word",
                      relief="flat", padx=10, pady=8, yscrollcommand=sb_dat.set, state="disabled")
        txt_dat.pack(side="left", fill="both", expand=True)
        sb_dat.config(command=txt_dat.yview)
        txt_dat.tag_configure("h", foreground=self.c_lavanda, font=("Segoe UI", 10.5, "bold"))
        txt_dat.tag_configure("ok", foreground="#86EFAC")
        txt_dat.tag_configure("warn", foreground="#F9A8D4")
        txt_dat.tag_configure("info", foreground=self.c_celeste)
        txt_dat.tag_configure("dim", foreground="#94A3B8", font=("Segoe UI", 8.5, "italic"))
        txt_dat.tag_configure("n", foreground=self.c_texto)
        return marco_dat, txt_dat

    def escribir(self, txt_dat, partes_dat):
        txt_dat.config(state="normal")
        txt_dat.delete("1.0", tk.END)
        for contenido_dat, tag_dat in partes_dat:
            txt_dat.insert(tk.END, contenido_dat, tag_dat)
        txt_dat.config(state="disabled")

    # ------------------------------------------------------------------ menú
    def construir_menu(self):
        barra_dat = tk.Menu(self.root)
        m_arch_dat = tk.Menu(barra_dat, tearoff=0)
        m_arch_dat.add_command(label="📂 Importar CSV…", command=self.importar_csv)
        m_arch_dat.add_command(label="💾 Exportar ranking a CSV…  (Ctrl+S)", command=self.exportar_csv)
        m_arch_dat.add_command(label="📝 Exportar reporte a TXT…", command=self.exportar_reporte)
        m_arch_dat.add_separator()
        m_arch_dat.add_command(label="Salir", command=self.root.destroy)
        barra_dat.add_cascade(label="Archivo", menu=m_arch_dat)

        m_edit_dat = tk.Menu(barra_dat, tearoff=0)
        m_edit_dat.add_command(label="↶ Deshacer  (Ctrl+Z)", command=self.deshacer)
        m_edit_dat.add_command(label="🎲 Datos aleatorios  (Ctrl+R)", command=self.datos_aleatorios)
        m_edit_dat.add_command(label="↺ Restaurar ejemplo  (F5)", command=self.restaurar_ejemplo)
        barra_dat.add_cascade(label="Edición", menu=m_edit_dat)

        m_ayuda_dat = tk.Menu(barra_dat, tearoff=0)
        m_ayuda_dat.add_command(label="⌨️ Atajos de teclado", command=self.mostrar_atajos)
        m_ayuda_dat.add_command(label="ℹ️ Acerca del algoritmo", command=self.mostrar_acerca)
        barra_dat.add_cascade(label="Ayuda", menu=m_ayuda_dat)
        self.root.config(menu=barra_dat)

    def mostrar_atajos(self):
        messagebox.showinfo(
            "Atajos de teclado",
            "Enter (en formulario)  →  Guardar / Añadir\n"
            "Enter (en búsqueda)  →  Buscar plato\n"
            "Supr  →  Eliminar plato(s) seleccionado(s)\n"
            "Ctrl+Z  →  Deshacer\n"
            "Ctrl+S  →  Exportar CSV\n"
            "Ctrl+R  →  Datos aleatorios\n"
            "F5  →  Restaurar ejemplo\n"
            "Esc  →  Limpiar resaltado y campos\n"
            "Doble clic en fila  →  Resaltar en el gráfico\n"
            "Clic derecho en fila  →  Menú contextual\n"
            "Clic en una barra  →  Resalta ese plato"
        )

    def mostrar_acerca(self):
        messagebox.showinfo(
            "Burbuja con bandera",
            "Burbuja con bandera compara pares adyacentes y los intercambia si están\n"
            "en el orden incorrecto. Si en una pasada NO hubo intercambios, la bandera\n"
            "queda en falso y el algoritmo se detiene antes.\n\n"
            "Criterios (de mayor a menor):\n  1° Ingreso total (precio × unidades)\n  2° Unidades vendidas (desempate)\n\n"
            "Mejor caso: n-1 comparaciones, 0 intercambios, 1 pasada.\n"
            "Peor caso: n(n-1)/2 comparaciones e intercambios."
        )

    # ------------------------------------------------------------------ construcción
    def construir_ui(self):
        # Encabezado
        header_dat = tk.Frame(self.root, bg=self.c_header, pady=10, padx=20)
        header_dat.pack(fill="x")
        tk.Label(
            header_dat,
            text="🍽️ RANKING DINÁMICO DE PLATOS • BURBUJA CON BANDERA & BÚSQUEDA SECUENCIAL",
            font=("Segoe UI", 14, "bold"), bg=self.c_header, fg="#F3E8FF"
        ).pack(side="left")

        # Barra de herramientas
        tools_dat = tk.Frame(self.root, bg=self.c_panel, padx=14, pady=6)
        tools_dat.pack(fill="x")
        for texto_dat, color_dat, cmd_dat, tip_dat in [
            ("↶ Deshacer", self.c_btn_gris, self.deshacer, "Revierte el último cambio (Ctrl+Z)"),
            ("↺ Restaurar", "#4C1D95", self.restaurar_ejemplo, "Vuelve a los 6 platos de ejemplo (F5)"),
            ("🎲 Aleatorio", self.c_btn_morado, self.datos_aleatorios, "Genera platos y ventas al azar (Ctrl+R)"),
            ("📂 Importar CSV", self.c_btn_azul, self.importar_csv, "Columnas: Plato, Precio, Unidades"),
            ("💾 Exportar CSV", self.c_btn_azul, self.exportar_csv, "Guarda el ranking actual (Ctrl+S)"),
            ("📝 Exportar reporte", self.c_btn_morado, self.exportar_reporte, "Guarda el reporte completo en .txt"),
            ("🧹 Limpiar resaltado", self.c_btn_rosa, self.limpiar_resaltado, "Quita los resaltados (Esc)"),
        ]:
            self.boton(tools_dat, texto_dat, color_dat, cmd_dat, tip_dat).pack(side="left", padx=(0, 6))

        # Barra de estado (abajo)
        barra_dat = tk.Frame(self.root, bg=self.c_header, padx=12, pady=4)
        barra_dat.pack(side="bottom", fill="x")
        self.lbl_status = tk.Label(barra_dat, text="", bg=self.c_header, fg="#F3E8FF", font=("Segoe UI", 9), anchor="w")
        self.lbl_status.pack(side="left", fill="x", expand=True)
        self.lbl_reloj = tk.Label(barra_dat, text="", bg=self.c_header, fg=self.c_celeste, font=("Segoe UI", 9, "bold"))
        self.lbl_reloj.pack(side="right")

        # Cuerpo principal
        main_dat = tk.Frame(self.root, bg=self.c_bg, padx=14, pady=12)
        main_dat.pack(fill="both", expand=True)

        left_dat = tk.Frame(main_dat, bg=self.c_bg)
        left_dat.pack(side="left", fill="both", expand=True, padx=(0, 10))

        right_dat = tk.Frame(main_dat, bg=self.c_panel, padx=12, pady=12, width=500)
        right_dat.pack(side="right", fill="both")
        right_dat.pack_propagate(False)

        self.construir_formulario(left_dat)
        self.construir_tabla(left_dat)
        self.construir_grafico(left_dat)
        self.construir_panel_derecho(right_dat)

    def construir_formulario(self, left_dat):
        form_box_dat = tk.LabelFrame(
            left_dat, text=" ➕ Gestión Dinámica de Platos (Agregar / Actualizar / Eliminar) ",
            font=("Segoe UI", 10, "bold"), bg=self.c_panel, fg=self.c_celeste,
            bd=1, relief="solid", padx=10, pady=8)
        form_box_dat.pack(fill="x", pady=(0, 8))

        def lbl(txt_dat, c_dat):
            tk.Label(form_box_dat, text=txt_dat, bg=self.c_panel, fg=self.c_texto,
                     font=("Segoe UI", 9)).grid(row=0, column=c_dat, padx=(0, 4))

        def ent(w_dat, c_dat):
            e_dat = tk.Entry(form_box_dat, width=w_dat, bg=self.c_bg, fg="white", insertbackground="white", font=("Segoe UI", 9))
            e_dat.grid(row=0, column=c_dat, padx=(0, 10))
            e_dat.bind("<Return>", lambda ev_dat: self.guardar_plato())
            return e_dat

        lbl("Plato:", 0); self.ent_nombre = ent(18, 1)
        lbl("Precio (S/):", 2); self.ent_precio = ent(8, 3)
        lbl("Unidades:", 4); self.ent_unidades = ent(8, 5)

        self.boton(form_box_dat, "Guardar / Añadir", self.c_btn_morado, self.guardar_plato,
                   "Si el plato ya existe, lo actualiza", padx=8, pady=3).grid(row=0, column=6, padx=(0, 5))
        self.boton(form_box_dat, "Eliminar Sel.", self.c_btn_azul, self.eliminar_seleccionado,
                   "Elimina los platos seleccionados (Supr)", padx=8, pady=3).grid(row=0, column=7, padx=(0, 5))
        self.boton(form_box_dat, "✖ Campos", self.c_btn_gris, self.limpiar_campos,
                   "Vacía el formulario", padx=8, pady=3).grid(row=0, column=8)

    def construir_tabla(self, left_dat):
        fila_titulo_dat = tk.Frame(left_dat, bg=self.c_bg)
        fila_titulo_dat.pack(fill="x", pady=(2, 4))
        tk.Label(
            fila_titulo_dat,
            text="🏆 Ranking (1° Ingreso ↓ | 2° Unidades ↓)",
            font=("Segoe UI", 10.5, "bold"), bg=self.c_bg, fg=self.c_lavanda
        ).pack(side="left")

        ent_f_dat = tk.Entry(fila_titulo_dat, textvariable=self.var_filtro, width=18, bg=self.c_panel, fg="white",
                         insertbackground="white", font=("Segoe UI", 9))
        ent_f_dat.pack(side="right")
        tk.Label(fila_titulo_dat, text="🔍 Filtrar:", bg=self.c_bg, fg=self.c_celeste,
                 font=("Segoe UI", 9)).pack(side="right", padx=(0, 4))
        self.var_filtro.trace_add("write", lambda *a_dat: self.actualizar_tabla())

        style = ttk.Style()
        style.theme_use("clam")
        style.configure("MoradoAzul.Treeview", background=self.c_panel, foreground=self.c_texto,
                        fieldbackground=self.c_panel, rowheight=26, font=("Segoe UI", 9.5))
        style.configure("MoradoAzul.Treeview.Heading", background="#4C1D95", foreground="#F3E8FF",
                        font=("Segoe UI", 9.5, "bold"))
        style.map("MoradoAzul.Treeview", background=[("selected", "#6D28D9")])
        style.configure("TNotebook", background=self.c_panel, borderwidth=0)
        style.configure("TNotebook.Tab", background="#312E81", foreground="#E0E7FF",
                        padding=(10, 4), font=("Segoe UI", 9, "bold"))
        style.map("TNotebook.Tab", background=[("selected", self.c_btn_morado)])

        cont_dat = tk.Frame(left_dat, bg=self.c_bg)
        cont_dat.pack(fill="x", pady=(0, 8))
        cols_dat = ("Puesto", "Plato", "Precio (S/)", "Unidades", "Ingreso (S/)", "% Total", "vs Promedio")
        self.tree = ttk.Treeview(cont_dat, columns=cols_dat, show="headings", height=7,
                                 style="MoradoAzul.Treeview", selectmode="extended")
        anchos_dat = [80, 150, 85, 75, 95, 70, 105]
        for col_dat, w_dat in zip(cols_dat, anchos_dat):
            self.tree.heading(col_dat, text=col_dat)
            self.tree.column(col_dat, anchor="center" if col_dat != "Plato" else "w", width=w_dat)
        sb_dat = ttk.Scrollbar(cont_dat, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb_dat.set)
        self.tree.pack(side="left", fill="x", expand=True)
        sb_dat.pack(side="right", fill="y")

        self.tree.tag_configure("destacado", background="#5B21B6", foreground="#FFFBEB")
        self.tree.tag_configure("bajo_umbral", background="#1E3A8A", foreground="#E0F2FE")
        self.tree.tag_configure("podio", foreground="#FDE68A")
        self.tree.bind("<<TreeviewSelect>>", self.on_select_fila)
        self.tree.bind("<Delete>", lambda e_dat: self.eliminar_seleccionado())
        self.tree.bind("<Double-1>", self.doble_clic_fila)
        self.tree.bind("<Button-3>", self.menu_contextual)
        self.tree.bind("<Button-2>", self.menu_contextual)

        self.menu_ctx = tk.Menu(self.root, tearoff=0)
        self.menu_ctx.add_command(label="✏️ Cargar en el formulario", command=self.ctx_cargar)
        self.menu_ctx.add_command(label="⭐ Resaltar en el gráfico", command=self.ctx_resaltar)
        self.menu_ctx.add_command(label="📋 Copiar nombre", command=self.ctx_copiar)
        self.menu_ctx.add_separator()
        self.menu_ctx.add_command(label="🗑️ Eliminar", command=self.eliminar_seleccionado)

    def construir_grafico(self, left_dat):
        fila_dat = tk.Frame(left_dat, bg=self.c_bg)
        fila_dat.pack(fill="x", pady=(0, 4))
        tk.Label(fila_dat, text="📊 Gráfico dinámico", font=("Segoe UI", 10, "bold"),
                 bg=self.c_bg, fg=self.c_celeste).pack(side="left")
        for texto_dat, valor_dat in [("Ingreso (S/)", "ingreso"), ("Unidades", "unidades")]:
            tk.Radiobutton(fila_dat, text=texto_dat, value=valor_dat, variable=self.var_metrica, bg=self.c_bg,
                           fg=self.c_texto, selectcolor=self.c_card, activebackground=self.c_bg,
                           activeforeground=self.c_lavanda, font=("Segoe UI", 9),
                           command=self.dibujar_grafico).pack(side="left", padx=(10, 0))
        tk.Label(fila_dat, text="Línea rosa = promedio | Celeste = umbral | Azul ≥ umbral | Morado < umbral",
                 bg=self.c_bg, fg="#94A3B8", font=("Segoe UI", 8)).pack(side="right")

        self.canvas = tk.Canvas(left_dat, bg=self.c_panel, height=250, highlightthickness=1,
                                highlightbackground="#6D28D9")
        self.canvas.pack(fill="both", expand=True)
        self.canvas.bind("<Configure>", lambda e_dat: self.dibujar_grafico())
        self.canvas.bind("<Button-1>", self.click_grafico)

    def construir_panel_derecho(self, right_dat):
        # ---- búsqueda
        search_box_dat = tk.Frame(right_dat, bg=self.c_card, padx=10, pady=10)
        search_box_dat.pack(fill="x", pady=(0, 8))
        tk.Label(search_box_dat, text="🔎 Búsqueda Secuencial en Vivo", font=("Segoe UI", 10, "bold"),
                 bg=self.c_card, fg="#EDE9FE").pack(anchor="w")

        row_b_dat = tk.Frame(search_box_dat, bg=self.c_card)
        row_b_dat.pack(fill="x", pady=(6, 0))
        self.ent_buscar = tk.Entry(row_b_dat, bg=self.c_bg, fg="white", insertbackground="white", font=("Segoe UI", 9.5))
        self.ent_buscar.insert(0, "Ceviche Clásico")
        self.ent_buscar.pack(side="left", fill="x", expand=True, padx=(0, 6))
        self.ent_buscar.bind("<Return>", lambda e_dat: self.buscar_plato_interactivo())
        self.boton(row_b_dat, "Buscar plato", self.c_btn_morado, self.buscar_plato_interactivo,
                   "Búsqueda secuencial por nombre (Enter)", padx=8).pack(side="left")

        row_u_dat = tk.Frame(search_box_dat, bg=self.c_card)
        row_u_dat.pack(fill="x", pady=(8, 0))
        tk.Label(row_u_dat, text="Umbral S/", bg=self.c_card, fg=self.c_texto, font=("Segoe UI", 9)).pack(side="left")
        e_u_dat = tk.Entry(row_u_dat, textvariable=self.var_umbral, width=7, bg=self.c_bg, fg="white",
                       insertbackground="white", font=("Segoe UI", 9.5), justify="center")
        e_u_dat.pack(side="left", padx=(4, 6))
        e_u_dat.bind("<Return>", lambda e_dat: self.aplicar_umbral())
        self.boton(row_u_dat, "Aplicar", self.c_btn_gris, self.aplicar_umbral,
                   "Cambia el umbral en todo el reporte y el gráfico", padx=6, pady=2).pack(side="left", padx=(0, 6))
        self.boton(row_u_dat, "1° < umbral", self.c_btn_azul, self.buscar_menor_umbral_interactivo,
                   "Primer plato del ranking bajo el umbral", padx=6, pady=2).pack(side="left", padx=(0, 4))
        self.boton(row_u_dat, "Todos < umbral", self.c_btn_rosa, self.buscar_todos_menor_umbral,
                   "Recorre todo el ranking y marca los que no llegan", padx=6, pady=2).pack(side="left")

        self.lbl_busqueda_vivo = tk.Label(search_box_dat, text="Listo para buscar en el ranking ordenado.",
                                          font=("Segoe UI", 9), bg=self.c_card, fg=self.c_celeste,
                                          wraplength=450, justify="left")
        self.lbl_busqueda_vivo.pack(anchor="w", pady=(8, 0))

        # ---- pestañas
        self.nb = ttk.Notebook(right_dat)
        self.nb.pack(fill="both", expand=True)
        f1_dat, self.txt_reporte = self.crear_texto(self.nb)
        f2_dat, self.txt_traza = self.crear_texto(self.nb)
        f3_dat, self.txt_stats = self.crear_texto(self.nb)
        self.nb.add(f1_dat, text="📋 Reporte")
        self.nb.add(f2_dat, text="🫧 Paso a paso")
        self.nb.add(f3_dat, text="📈 Estadísticas")
        self.tab_traza = f2_dat

        # ---- controles de animación y copia
        ctrl_dat = tk.Frame(right_dat, bg=self.c_panel, pady=8)
        ctrl_dat.pack(fill="x")
        self.btn_anim = self.boton(ctrl_dat, "▶ Animar burbuja", self.c_btn_morado, self.toggle_animacion,
                                   "Muestra cada comparación sobre el gráfico (con los datos sin ordenar)")
        self.btn_anim.pack(side="left")
        tk.Label(ctrl_dat, text="  Velocidad:", bg=self.c_panel, fg=self.c_texto, font=("Segoe UI", 8)).pack(side="left")
        tk.Scale(ctrl_dat, from_=900, to=80, orient="horizontal", variable=self.var_vel, showvalue=False,
                 length=90, bg=self.c_panel, fg=self.c_texto, troughcolor=self.c_card,
                 highlightthickness=0, bd=0).pack(side="left", padx=(2, 6))
        self.boton(ctrl_dat, "📋 Copiar", self.c_btn_azul, self.copiar_reporte,
                   "Copia el reporte al portapapeles", padx=8).pack(side="right")

    # ------------------------------------------------------------------ atajos
    def configurar_atajos(self):
        self.root.bind("<Control-z>", lambda e_dat: self.deshacer())
        self.root.bind("<Control-s>", lambda e_dat: self.exportar_csv())
        self.root.bind("<Control-r>", lambda e_dat: self.datos_aleatorios())
        self.root.bind("<F5>", lambda e_dat: self.restaurar_ejemplo())
        self.root.bind("<Escape>", lambda e_dat: (self.limpiar_resaltado(), self.limpiar_campos()))

    # ------------------------------------------------------------------ datos / edición
    def push_undo(self):
        self.historial.append([f_dat[:] for f_dat in self.platos_base])
        if len(self.historial) > 50:
            self.historial.pop(0)

    def deshacer(self):
        if not self.historial:
            self.status("ℹ️ No hay nada que deshacer.")
            return
        self.platos_base = self.historial.pop()
        self.resaltados = set()
        self.recalcular_todo()
        self.status("↶ Último cambio revertido.")

    def guardar_plato(self):
        nombre_dat = self.ent_nombre.get().strip()
        if not nombre_dat:
            messagebox.showwarning("Dato faltante", "Escribe el nombre del plato.")
            return
        try:
            precio_dat = float(self.ent_precio.get().replace(",", "."))
            unidades_dat = int(self.ent_unidades.get())
            if precio_dat <= 0 or unidades_dat < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error de formato", "Ingresa un precio mayor a 0 y unidades enteras (>= 0).")
            return

        self.push_undo()
        actualizado_dat = False
        for fila_dat in self.platos_base:
            if fila_dat[0].lower() == nombre_dat.lower():
                fila_dat[0], fila_dat[1], fila_dat[2] = nombre_dat, precio_dat, unidades_dat
                actualizado_dat = True
                break
        if not actualizado_dat:
            self.platos_base.append([nombre_dat, precio_dat, unidades_dat])

        self.limpiar_campos()
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"{'✏️ Plato actualizado' if actualizado_dat else '➕ Plato añadido'}: {nombre_dat}")

    def limpiar_campos(self):
        for e_dat in (self.ent_nombre, self.ent_precio, self.ent_unidades):
            e_dat.delete(0, tk.END)

    def nombres_seleccionados(self):
        return [self.tree.item(s_dat, "values")[1] for s_dat in self.tree.selection()]

    def eliminar_seleccionado(self):
        nombres_dat = self.nombres_seleccionados()
        if not nombres_dat:
            messagebox.showinfo("Sin selección", "Selecciona un plato de la tabla para eliminarlo.")
            return
        restantes_dat = [p_dat for p_dat in self.platos_base if p_dat[0] not in nombres_dat]
        if not restantes_dat:
            messagebox.showwarning("Mínimo requerido", "Debe quedar al menos 1 plato en el ranking.")
            return
        if len(nombres_dat) > 1 and not messagebox.askyesno("Confirmar", f"¿Eliminar {len(nombres_dat)} platos?"):
            return
        self.push_undo()
        self.platos_base = restantes_dat
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🗑️ Eliminado(s): {', '.join(nombres_dat)}")

    def restaurar_ejemplo(self):
        self.push_undo()
        self.platos_base = [fila_dat[:] for fila_dat in CTE_PLATOS_INICIALES]
        self.resaltados = set()
        self.var_umbral.set("250")
        self.recalcular_todo()
        self.lbl_busqueda_vivo.config(text="Datos restaurados al ejemplo inicial.")
        self.status("↺ Ejemplo restaurado.")

    def datos_aleatorios(self):
        self.push_undo()
        k_dat = random.randint(6, 9)
        nombres_dat = random.sample(CTE_POOL_PLATOS, k_dat)
        self.platos_base = [
            [n, round(random.randint(16, 80) / 2, 1), random.randint(3, 25)] for n in nombres_dat
        ]
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🎲 Se generaron {k_dat} platos al azar.")

    def importar_csv(self):
        ruta_dat = filedialog.askopenfilename(title="Importar platos", filetypes=[("CSV", "*.csv"), ("Todos", "*.*")])
        if not ruta_dat:
            return
        try:
            with open(ruta_dat, newline="", encoding="utf-8-sig") as f_dat:
                muestra_dat = f_dat.read(2048)
                f_dat.seek(0)
                try:
                    dialecto_dat = csv.Sniffer().sniff(muestra_dat, delimiters=",;\t")
                except csv.Error:
                    dialecto_dat = csv.excel
                nuevos_dat = []
                for fila_dat in csv.reader(f_dat, dialecto_dat):
                    if len(fila_dat) < 3:
                        continue
                    try:
                        nuevos_dat.append([fila_dat[0].strip(), float(fila_dat[1].replace(",", ".")), int(float(fila_dat[2]))])
                    except ValueError:
                        continue  # encabezado u fila inválida
            if not nuevos_dat:
                messagebox.showwarning("Importar", "No se encontraron filas válidas (Plato, Precio, Unidades).")
                return
            resp_dat = messagebox.askyesnocancel("Importar", f"Se leyeron {len(nuevos_dat)} platos.\n\n"
                                             "Sí = reemplazar los actuales\nNo = agregarlos a los actuales")
            if resp_dat is None:
                return
            self.push_undo()
            if resp_dat:
                self.platos_base = nuevos_dat
            else:
                existentes_dat = {p_dat[0].lower(): p_dat for p_dat in self.platos_base}
                for n in nuevos_dat:
                    if n[0].lower() in existentes_dat:
                        existentes_dat[n[0].lower()][1:] = n[1:]
                    else:
                        self.platos_base.append(n)
            self.resaltados = set()
            self.recalcular_todo()
            self.status(f"📂 Importados {len(nuevos_dat)} platos desde {ruta_dat.split('/')[-1]}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo leer el archivo:\n{err}")

    def exportar_csv(self):
        ruta_dat = filedialog.asksaveasfilename(title="Exportar ranking", defaultextension=".csv",
                                            initialfile="ranking_platos.csv", filetypes=[("CSV", "*.csv")])
        if not ruta_dat:
            return
        try:
            with open(ruta_dat, "w", newline="", encoding="utf-8-sig") as f_dat:
                w_dat = csv.writer(f_dat)
                w_dat.writerow(["Puesto", "Plato", "Precio", "Unidades", "Ingreso"])
                for i_dat, p_dat in enumerate(self.ranking, 1):
                    w_dat.writerow([i_dat, p_dat[0], f"{p_dat[1]:.2f}", p_dat[2], f"{p_dat[3]:.2f}"])
            self.status(f"💾 Ranking exportado: {ruta_dat}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo guardar:\n{err}")

    def exportar_reporte(self):
        ruta_dat = filedialog.asksaveasfilename(title="Exportar reporte", defaultextension=".txt",
                                            initialfile="reporte_ranking.txt", filetypes=[("Texto", "*.txt")])
        if not ruta_dat:
            return
        try:
            with open(ruta_dat, "w", encoding="utf-8") as f_dat:
                f_dat.write(self.reporte_plano)
            self.status(f"📝 Reporte exportado: {ruta_dat}")
        except OSError as err:
            messagebox.showerror("Error", f"No se pudo guardar:\n{err}")

    def copiar_reporte(self):
        self.root.clipboard_clear()
        self.root.clipboard_append(self.reporte_plano)
        self.status("📋 Reporte copiado al portapapeles.")

    # ------------------------------------------------------------------ selección / menú contextual
    def on_select_fila(self, event_dat):
        sel_dat = self.tree.selection()
        if not sel_dat:
            return
        nombre_dat = self.tree.item(sel_dat[0], "values")[1]
        for p_dat in self.platos_base:
            if p_dat[0] == nombre_dat:
                self.limpiar_campos()
                self.ent_nombre.insert(0, p_dat[0])
                self.ent_precio.insert(0, str(p_dat[1]))
                self.ent_unidades.insert(0, str(p_dat[2]))
                break

    def doble_clic_fila(self, event_dat):
        item_dat = self.tree.identify_row(event_dat.y)
        if item_dat:
            self.resaltados = {int(item_dat)}
            self.actualizar_tabla()
            self.dibujar_grafico()

    def menu_contextual(self, event_dat):
        item_dat = self.tree.identify_row(event_dat.y)
        if item_dat:
            if item_dat not in self.tree.selection():
                self.tree.selection_set(item_dat)
            self.menu_ctx.tk_popup(event_dat.x_root, event_dat.y_root)

    def ctx_cargar(self):
        self.on_select_fila(None)
        self.ent_nombre.focus_set()

    def ctx_resaltar(self):
        self.resaltados = {int(s_dat) for s_dat in self.tree.selection()}
        self.actualizar_tabla()
        self.dibujar_grafico()

    def ctx_copiar(self):
        nombres_dat = self.nombres_seleccionados()
        if nombres_dat:
            self.root.clipboard_clear()
            self.root.clipboard_append(nombres_dat[0])
            self.status(f"📋 Copiado: {nombres_dat[0]}")

    def limpiar_resaltado(self):
        self.resaltados = set()
        self.actualizar_tabla()
        self.dibujar_grafico()
        self.status("🧹 Resaltado limpiado.")

    # ------------------------------------------------------------------ umbral
    def aplicar_umbral(self):
        try:
            u_dat = float(self.var_umbral.get().replace(",", "."))
            if u_dat < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Umbral inválido", "Ingresa un número mayor o igual a 0.")
            self.var_umbral.set(f"{self.umbral_actual:g}")
            return
        self.umbral_actual = u_dat
        self.resaltados = set()
        self.recalcular_todo()
        self.status(f"🎯 Umbral actualizado a S/ {u_dat:.2f}")

    # ------------------------------------------------------------------ cálculo principal
    def recalcular_todo(self):
        self.detener_animacion(silencioso=True)

        # 1. Ingreso de cada plato: [nombre, precio, unidades, ingreso]
        self.original = [[n, pr_dat, un_dat, round(pr_dat * un_dat, 2)] for n, pr_dat, un_dat in self.platos_base]

        # 2. Burbuja con bandera (2 criterios), guardando los pasos
        self.frames = []
        self.ranking, self.comp, self.inter, self.pas = burbuja_bandera_dos_criterios(self.original, self.frames)

        # 3. Métricas generales
        n = len(self.ranking)
        self.ingreso_total = sum(p_dat[3] for p_dat in self.ranking)
        self.promedio = self.ingreso_total / n
        self.num_sobre_prom = sum(1 for p_dat in self.ranking if p_dat[3] > self.promedio)
        self.unidades_totales = sum(p_dat[2] for p_dat in self.ranking)
        self.mas_vendido = max(self.ranking, key=lambda x_dat: x_dat[2])

        # 4. Búsquedas secuenciales
        u_dat = self.umbral_actual
        self.ejemplo_existente = self.ranking[0][0]
        self.p_ex, self.d_ex, self.pas_ex = busqueda_secuencial_nombre(self.ranking, self.ejemplo_existente)
        self.p_no, _, self.pas_no = busqueda_secuencial_nombre(self.ranking, "Plato Inexistente XYZ")
        self.p_u, self.d_u, self.pas_u = busqueda_secuencial_primer_menor_umbral(self.ranking, u_dat)
        self.lista_u, _ = busqueda_secuencial_todos_menor_umbral(self.ranking, u_dat)

        # 5. Escenarios extra: ya ordenado e invertido
        _, self.comp_ord, self.inter_ord, self.pas_ord = burbuja_bandera_dos_criterios(self.ranking)
        _, self.comp_inv, self.inter_inv, self.pas_inv = burbuja_bandera_dos_criterios(self.ranking[::-1])

        self.actualizar_tabla()
        self.actualizar_reporte()
        self.actualizar_traza()
        self.actualizar_estadisticas()
        self.dibujar_grafico()
        self.status(f"✅ {n} platos | Ingreso total S/ {self.ingreso_total:.2f} | "
                    f"{self.comp} comparaciones, {self.inter} intercambios, {self.pas} pasadas")

    # ------------------------------------------------------------------ tabla
    def actualizar_tabla(self):
        for item_dat in self.tree.get_children():
            self.tree.delete(item_dat)

        filtro_dat = self.var_filtro.get().strip().lower()
        medallas_dat = {1: "🥇", 2: "🥈", 3: "🥉"}
        for idx_dat, p_dat in enumerate(self.ranking, start=1):
            if filtro_dat and filtro_dat not in p_dat[0].lower():
                continue
            dif_dat = p_dat[3] - self.promedio
            txt_dif_dat = f"+S/{dif_dat:.2f}" if dif_dat >= 0 else f"-S/{abs(dif_dat):.2f}"
            pct_dat = p_dat[3] / self.ingreso_total * 100 if self.ingreso_total else 0
            tags = ()
            if idx_dat in self.resaltados:
                tags = ("destacado",)
            elif p_dat[3] < self.umbral_actual:
                tags = ("bajo_umbral",)
            elif idx_dat <= 3:
                tags = ("podio",)

            self.tree.insert(
                "", "end", iid=str(idx_dat),
                values=(f"{medallas_dat.get(idx_dat, '')} #{idx_dat}".strip(), p_dat[0], f"S/ {p_dat[1]:.2f}", p_dat[2],
                        f"S/ {p_dat[3]:.2f}", f"{pct_dat:.1f}%", txt_dif_dat),
                tags=tags)

    # ------------------------------------------------------------------ reporte
    def actualizar_reporte(self):
        n = len(self.ranking)
        u_dat = self.umbral_actual
        R_dat = []

        def h(t_dat):
            R_dat.append(("\n" + t_dat + "\n", "h"))

        def l(t_dat, tag_dat="n"):
            R_dat.append(("   " + t_dat + "\n", tag_dat))

        R_dat.append((f"Reporte generado: {datetime.now():%d/%m/%Y %H:%M:%S}  |  Umbral: S/ {u_dat:.2f}\n", "dim"))

        h("1️⃣ INGRESO POR PLATO (Precio × Unidades)")
        for p_dat in self.ranking:
            l(f"• {p_dat[0]}: S/ {p_dat[1]:.2f} × {p_dat[2]} = S/ {p_dat[3]:.2f}")

        h("2️⃣ RANKING CON BURBUJA CON BANDERA (2 criterios)")
        l("Criterio 1: mayor ingreso (S/) | Criterio 2: más unidades vendidas.", "dim")
        medallas_dat = {1: "🥇", 2: "🥈", 3: "🥉"}
        for i_dat, p_dat in enumerate(self.ranking, 1):
            l(f"{medallas_dat.get(i_dat, '  ')} #{i_dat}  {p_dat[0]} — S/ {p_dat[3]:.2f} ({p_dat[2]} u)")

        h("3️⃣ RESUMEN DE VENTAS")
        l(f"• Ingreso total: S/ {self.ingreso_total:.2f}")
        l(f"• Ingreso promedio por plato: S/ {self.promedio:.2f}")
        l(f"• Platos que superan el promedio: {self.num_sobre_prom} de {n}")
        l(f"• Unidades totales vendidas: {self.unidades_totales}")
        l(f"• Plato más vendido: {self.mas_vendido[0]} ({self.mas_vendido[2]} unidades)")

        h("4️⃣ BÚSQUEDA SECUENCIAL")
        l(f"• (a) Existe ('{self.d_ex[0]}'): Puesto #{self.p_ex} ({self.pas_ex} comparaciones)", "ok")
        l(f"• (a) No existe ('Plato Inexistente XYZ'): No encontrado ({self.pas_no} comparaciones)", "warn")
        if self.d_u:
            l(f"• (b) 1° con ingreso < S/ {u_dat:.2f}: Puesto #{self.p_u} — {self.d_u[0]} "
              f"(S/ {self.d_u[3]:.2f}, en {self.pas_u} pasos)", "info")
            l(f"• Total de platos bajo el umbral: {len(self.lista_u)} de {n}")
        else:
            l(f"• (b) Ningún plato tiene ingreso < S/ {u_dat:.2f} (revisados {self.pas_u})", "info")

        h("5️⃣ TRABAJO DEL ALGORITMO Y ESCENARIOS EXTRA")
        l(f"• Caso original: {self.comp} comp. | {self.inter} interc. | {self.pas} pasadas")
        l(f"• Ya ordenado:   {self.comp_ord} comp. | {self.inter_ord} interc. | {self.pas_ord} pasadas")
        l(f"• Invertido:     {self.comp_inv} comp. | {self.inter_inv} interc. | {self.pas_inv} pasadas")
        l(f"• Teoría con n = {n}: mejor caso {n - 1} comp.; peor caso {n * (n - 1) // 2} comp.", "dim")

        h("6️⃣ INTERPRETACIÓN DE RESULTADOS")
        lider_dat = self.ranking[0]
        if lider_dat[0] == self.mas_vendido[0]:
            l(f"• {lider_dat[0]} lidera en ingresos y además es el más vendido: precio y demanda se refuerzan.")
        else:
            l(f"• El liderazgo de ingresos no coincide con el más vendido: {lider_dat[0]} lidera con "
              f"S/ {lider_dat[3]:.2f} (precio S/ {lider_dat[1]:.2f}), mientras {self.mas_vendido[0]} vende más "
              f"unidades ({self.mas_vendido[2]}). Un precio mayor puede generar más caja con menos porciones.")
        l(f"• {self.num_sobre_prom} de {n} platos superan el promedio (S/ {self.promedio:.2f}); "
          f"el resto aporta menos de lo esperado.")
        l(f"• La bandera detiene el algoritmo apenas una pasada no hace intercambios: ya ordenado necesita solo "
          f"{self.comp_ord} comparaciones y {self.inter_ord} intercambios, mientras que invertido exige "
          f"{self.comp_inv} comparaciones y {self.inter_inv} intercambios.")
        if self.d_u:
            l(f"• La búsqueda secuencial recorre desde el puesto #1; como el ranking está ordenado, el primer "
              f"plato bajo S/ {u_dat:.2f} marca el 'corte': desde el puesto #{self.p_u} todos quedan por debajo.")
        else:
            l(f"• Todos los platos alcanzan S/ {u_dat:.2f}: la búsqueda recorrió los {n} elementos sin hallar corte.")

        self.escribir(self.txt_reporte, R_dat)
        self.reporte_plano = "".join(t_dat for t_dat, _ in R_dat)

    # ------------------------------------------------------------------ paso a paso
    def actualizar_traza(self):
        R_dat = [("Burbuja con bandera sobre los datos en el orden en que fueron ingresados.\n"
              "Se compara (ingreso, unidades) del par j y j+1; si el de la izquierda es MENOR, se intercambian.\n", "dim")]
        pasadas_dat = {}
        for arr_dat, j_dat, cambio_dat, pas_dat in self.frames[1:]:
            pasadas_dat.setdefault(pas_dat, []).append((arr_dat, j_dat, cambio_dat))

        for pas_dat, eventos_dat in pasadas_dat.items():
            R_dat.append((f"\nPASADA {pas_dat}\n", "h"))
            hubo_dat = False
            for arr_dat, j_dat, cambio_dat in eventos_dat:
                a_dat, b_dat = (arr_dat[j_dat + 1], arr_dat[j_dat]) if cambio_dat else (arr_dat[j_dat], arr_dat[j_dat + 1])  # estado ANTES de comparar
                txt_dat = (f"   j={j_dat}: {a_dat[0]} (S/{a_dat[3]:.0f}, {a_dat[2]}u)  vs  {b_dat[0]} (S/{b_dat[3]:.0f}, {b_dat[2]}u)  → "
                       f"{'INTERCAMBIA' if cambio_dat else 'no cambia'}\n")
                R_dat.append((txt_dat, "warn" if cambio_dat else "n"))
                hubo_dat = hubo_dat or cambio_dat
            if hubo_dat:
                R_dat.append(("   🚩 bandera = VERDADERA → continúa otra pasada\n", "info"))
            else:
                R_dat.append(("   🏁 bandera = FALSA (sin intercambios) → el algoritmo se detiene\n", "ok"))
            R_dat.append(("   Orden: " + " > ".join(p_dat[0] for p_dat in eventos_dat[-1][0]) + "\n", "dim"))

        R_dat.append((f"\nTOTAL: {self.comp} comparaciones | {self.inter} intercambios | {self.pas} pasadas\n", "h"))
        self.escribir(self.txt_traza, R_dat)

    # ------------------------------------------------------------------ estadísticas
    def actualizar_estadisticas(self):
        n = len(self.ranking)
        ingresos_dat = [p_dat[3] for p_dat in self.ranking]
        mediana_dat = statistics.median(ingresos_dat)
        desv_dat = statistics.pstdev(ingresos_dat) if n > 1 else 0.0
        cv_dat = desv_dat / self.promedio * 100 if self.promedio else 0
        precio_prom_dat = sum(p_dat[1] for p_dat in self.ranking) / n
        ticket_dat = self.ingreso_total / self.unidades_totales if self.unidades_totales else 0
        mayor_dat, menor_dat = self.ranking[0], self.ranking[-1]

        acum_dat, k80_dat = 0.0, 0
        for p_dat in self.ranking:
            acum_dat += p_dat[3]
            k80_dat += 1
            if self.ingreso_total and acum_dat >= 0.8 * self.ingreso_total:
                break
        top3_dat = sum(p_dat[3] for p_dat in self.ranking[:3])
        pct3_dat = top3_dat / self.ingreso_total * 100 if self.ingreso_total else 0
        menos_vendido_dat = min(self.ranking, key=lambda x_dat: x_dat[2])

        R_dat = [("📈 ESTADÍSTICAS DEL MENÚ\n", "h"),
             (f"\n• Platos en el ranking: {n}\n"
              f"• Mayor ingreso: {mayor_dat[0]} (S/ {mayor_dat[3]:.2f})\n"
              f"• Menor ingreso: {menor_dat[0]} (S/ {menor_dat[3]:.2f})\n"
              f"• Rango de ingresos: S/ {mayor_dat[3] - menor_dat[3]:.2f}\n"
              f"• Mediana de ingresos: S/ {mediana_dat:.2f}\n"
              f"• Desviación estándar: S/ {desv_dat:.2f}  (coef. de variación {cv_dat:.1f}%)\n", "n"),
             ("\n💰 PRECIOS Y VENTAS\n", "h"),
             (f"\n• Precio promedio (simple): S/ {precio_prom_dat:.2f}\n"
              f"• Precio promedio ponderado por unidad vendida: S/ {ticket_dat:.2f}\n"
              f"• Unidades promedio por plato: {self.unidades_totales / n:.1f}\n"
              f"• Menos vendido: {menos_vendido_dat[0]} ({menos_vendido_dat[2]} u)\n", "n"),
             ("\n🎯 CONCENTRACIÓN (Pareto)\n", "h"),
             (f"\n• El Top 3 aporta el {pct3_dat:.1f}% del ingreso total.\n"
              f"• Se necesitan {k80_dat} de {n} platos para alcanzar el 80% del ingreso.\n", "n"),
             (f"\n• Platos bajo el umbral (S/ {self.umbral_actual:.2f}): {len(self.lista_u)} de {n}\n", "info")]
        self.escribir(self.txt_stats, R_dat)

    # ------------------------------------------------------------------ gráfico
    def dibujar_grafico(self):
        c_dat = self.canvas
        c_dat.delete("all")
        self.barras = []
        w_dat, h = c_dat.winfo_width(), c_dat.winfo_height()
        data_dat = self.anim_data if self.anim_data is not None else self.ranking
        if w_dat < 150 or h < 110 or not data_dat:
            return

        idx_dat = 3 if self.var_metrica.get() == "ingreso" else 2
        simb_dat = "S/" if idx_dat == 3 else ""
        vals_dat = [p_dat[idx_dat] for p_dat in data_dat]
        prom_dat = sum(vals_dat) / len(vals_dat)
        u_dat = self.umbral_actual
        max_val_dat = max(max(vals_dat), prom_dat, u_dat if idx_dat == 3 else 0, 1.0)

        ml_dat, mr_dat, ms_dat, mi_dat = 52, 20, 26, 46
        aw_dat = max(w_dat - ml_dat - mr_dat, 60)
        ah_dat = max(h - ms_dat - mi_dat, 40)
        y_base_dat = ms_dat + ah_dat

        # Cuadrícula y eje Y
        for k_dat in range(5):
            v_dat = max_val_dat * k_dat / 4
            y_dat = y_base_dat - (v_dat / max_val_dat) * ah_dat
            c_dat.create_line(ml_dat, y_dat, w_dat - mr_dat, y_dat, fill="#2E2766")
            c_dat.create_text(ml_dat - 6, y_dat, text=f"{v_dat:.0f}", anchor="e", fill="#8B8FC7", font=("Segoe UI", 8))

        titulo_dat = "Ingreso por plato (S/)" if idx_dat == 3 else "Unidades vendidas"
        if self.animando:
            titulo_dat += "  •  ANIMACIÓN (orden de ingreso → ordenado)"
        c_dat.create_text(ml_dat, 10, text=titulo_dat, anchor="w", fill=self.c_lavanda, font=("Segoe UI", 8.5, "bold"))

        # Línea de promedio
        y_prom_dat = y_base_dat - (prom_dat / max_val_dat) * ah_dat
        c_dat.create_line(ml_dat - 5, y_prom_dat, w_dat - mr_dat, y_prom_dat, fill="#F472B6", dash=(5, 4), width=1.8)
        c_dat.create_text(w_dat - mr_dat - 4, y_prom_dat - 9, text=f"Prom: {simb_dat}{prom_dat:.0f}", anchor="e",
                      fill="#F9A8D4", font=("Segoe UI", 8, "bold"))

        # Línea de umbral (solo ingreso)
        if idx_dat == 3:
            y_u_dat = y_base_dat - (u_dat / max_val_dat) * ah_dat
            c_dat.create_line(ml_dat - 5, y_u_dat, w_dat - mr_dat, y_u_dat, fill="#7DD3FC", dash=(2, 3), width=1.5)
            c_dat.create_text(ml_dat + 4, y_u_dat - 9, text=f"Umbral: S/{u_dat:.0f}", anchor="w",
                          fill="#7DD3FC", font=("Segoe UI", 8, "bold"))

        n = len(data_dat)
        hueco_dat = aw_dat / n
        ancho_dat = max(min(hueco_dat * 0.62, 68), 16)
        for i_dat, p_dat in enumerate(data_dat):
            cx_dat = ml_dat + i_dat * hueco_dat + hueco_dat / 2
            x0_dat, x1_dat = cx_dat - ancho_dat / 2, cx_dat + ancho_dat / 2
            alto_dat = (p_dat[idx_dat] / max_val_dat) * ah_dat
            y0_dat = y_base_dat - alto_dat

            if self.animando and self.anim_hl and self.anim_hl[0] is not None and i_dat in (self.anim_hl[0], self.anim_hl[0] + 1):
                fill_c_dat, out_c_dat = ("#F472B6", "#FDF2F8") if self.anim_hl[1] else ("#38BDF8", "#E0F2FE")
            elif not self.animando and (i_dat + 1) in self.resaltados:
                fill_c_dat, out_c_dat = "#A855F7", "#FEF08A"
            elif idx_dat == 3 and p_dat[3] < u_dat:
                fill_c_dat, out_c_dat = "#7C3AED", "#DDD6FE"
            else:
                fill_c_dat, out_c_dat = "#3B82F6", "#BFDBFE"

            c_dat.create_rectangle(x0_dat, y0_dat, x1_dat, y_base_dat, fill=fill_c_dat, outline=out_c_dat, width=1.5)
            c_dat.create_text(cx_dat, y0_dat - 10, text=f"{simb_dat}{p_dat[idx_dat]:.0f}", fill="white", font=("Segoe UI", 8.5, "bold"))
            etiqueta_dat = p_dat[0] if len(p_dat[0]) <= 10 else p_dat[0][:9] + "…"
            c_dat.create_text(cx_dat, y_base_dat + 13, text=etiqueta_dat, fill=self.c_lavanda, font=("Segoe UI", 8.5))
            if not self.animando:
                med_dat = {0: "🥇", 1: "🥈", 2: "🥉"}.get(i_dat, f"#{i_dat + 1}")
                c_dat.create_text(cx_dat, y_base_dat + 30, text=med_dat, fill="#FDE68A", font=("Segoe UI", 9))
            self.barras.append((x0_dat, x1_dat, i_dat))

    def click_grafico(self, event_dat):
        if self.animando or self.anim_data is not None:
            return
        for x0_dat, x1_dat, i_dat in self.barras:
            if x0_dat <= event_dat.x <= x1_dat:
                p_dat = self.ranking[i_dat]
                self.resaltados = {i_dat + 1}
                self.actualizar_tabla()
                self.dibujar_grafico()
                self.status(f"⭐ #{i_dat + 1} {p_dat[0]} — S/ {p_dat[3]:.2f} ({p_dat[2]} unidades)")
                return

    # ------------------------------------------------------------------ animación
    def toggle_animacion(self):
        if self.animando:
            self.detener_animacion()
            return
        if len(self.frames) < 2:
            self.status("ℹ️ Se necesitan al menos 2 platos para animar.")
            return
        self.resaltados = set()
        self.actualizar_tabla()
        self.animando = True
        self.anim_i = 0
        self.btn_anim.config(text="⏹ Detener animación")
        self.nb.select(self.tab_traza)
        self.paso_animacion()

    def paso_animacion(self):
        if not self.animando:
            return
        if self.anim_i >= len(self.frames):
            self.detener_animacion()
            self.status("🎉 Animación completada: el ranking quedó ordenado.")
            return
        arr_dat, j_dat, cambio_dat, pas_dat = self.frames[self.anim_i]
        self.anim_data = arr_dat
        self.anim_hl = (j_dat, cambio_dat)
        self.dibujar_grafico()
        if j_dat is None:
            self.status("▶ Datos en el orden original (sin ordenar)…")
        else:
            a_dat, b_dat = arr_dat[j_dat], arr_dat[j_dat + 1]
            self.status(f"🫧 Pasada {pas_dat}, j={j_dat}: comparando {arr_dat[j_dat][0]} y {arr_dat[j_dat + 1][0]} → "
                        f"{'INTERCAMBIO' if cambio_dat else 'sin cambio'}")
        self.anim_i += 1
        self.anim_job = self.root.after(self.var_vel.get(), self.paso_animacion)

    def detener_animacion(self, silencioso=False):
        if self.anim_job is not None:
            self.root.after_cancel(self.anim_job)
            self.anim_job = None
        was_dat = self.animando
        self.animando = False
        self.anim_data = None
        self.anim_hl = None
        self.btn_anim.config(text="▶ Animar burbuja")
        if was_dat and not silencioso:
            self.dibujar_grafico()
            self.status("⏹ Animación detenida.")

    # ------------------------------------------------------------------ búsquedas interactivas
    def buscar_plato_interactivo(self):
        nombre_dat = self.ent_buscar.get().strip()
        if not nombre_dat:
            messagebox.showinfo("Búsqueda", "Escribe un nombre de plato para buscar.")
            return
        puesto_dat, plato_dat, pasos_dat = busqueda_secuencial_nombre(self.ranking, nombre_dat)
        if puesto_dat is not None:
            self.resaltados = {puesto_dat}
            self.lbl_busqueda_vivo.config(
                text=f"✅ '{plato_dat[0]}' está en el Puesto #{puesto_dat} (Ingreso: S/ {plato_dat[3]:.2f}, {pasos_dat} pasos).")
        else:
            self.resaltados = set()
            sugeridos_dat = difflib.get_close_matches(nombre_dat, [p_dat[0] for p_dat in self.ranking], n=2, cutoff=0.5)
            extra_dat = f" ¿Quisiste decir: {' o '.join(sugeridos_dat)}?" if sugeridos_dat else ""
            self.lbl_busqueda_vivo.config(
                text=f"❌ '{nombre_dat}' no existe en el ranking ({pasos_dat} pasos secuenciales).{extra_dat}")
        self.actualizar_tabla()
        self.dibujar_grafico()
        if puesto_dat is not None and self.tree.exists(str(puesto_dat)):
            self.tree.see(str(puesto_dat))

    def buscar_menor_umbral_interactivo(self):
        self.aplicar_umbral_silencioso()
        u_dat = self.umbral_actual
        puesto_dat, plato_dat, pasos_dat = busqueda_secuencial_primer_menor_umbral(self.ranking, u_dat)
        if puesto_dat is not None:
            self.resaltados = {puesto_dat}
            self.lbl_busqueda_vivo.config(
                text=f"🎯 1° < S/{u_dat:.0f}: Puesto #{puesto_dat} — {plato_dat[0]} (S/ {plato_dat[3]:.2f}, en {pasos_dat} pasos).")
        else:
            self.resaltados = set()
            self.lbl_busqueda_vivo.config(text=f"ℹ️ Todos los platos tienen ingreso ≥ S/ {u_dat:.2f} ({pasos_dat} pasos).")
        self.actualizar_tabla()
        self.dibujar_grafico()
        if puesto_dat is not None and self.tree.exists(str(puesto_dat)):
            self.tree.see(str(puesto_dat))

    def buscar_todos_menor_umbral(self):
        self.aplicar_umbral_silencioso()
        u_dat = self.umbral_actual
        lista_dat, pasos_dat = busqueda_secuencial_todos_menor_umbral(self.ranking, u_dat)
        self.resaltados = {pu_dat for pu_dat, _ in lista_dat}
        if lista_dat:
            nombres_dat = ", ".join(f"#{pu_dat} {p_dat[0]}" for pu_dat, p_dat in lista_dat)
            self.lbl_busqueda_vivo.config(text=f"📉 {len(lista_dat)} plato(s) < S/{u_dat:.0f} ({pasos_dat} pasos): {nombres_dat}")
        else:
            self.lbl_busqueda_vivo.config(text=f"✅ Ningún plato está por debajo de S/ {u_dat:.2f} ({pasos_dat} pasos).")
        self.actualizar_tabla()
        self.dibujar_grafico()

    def aplicar_umbral_silencioso(self):
        """Si el usuario cambió el umbral sin pulsar 'Aplicar', lo toma antes de buscar."""
        try:
            u_dat = float(self.var_umbral.get().replace(",", "."))
            if u_dat >= 0 and u_dat != self.umbral_actual:
                self.umbral_actual = u_dat
                self.recalcular_todo()
        except ValueError:
            self.var_umbral.set(f"{self.umbral_actual:g}")


if __name__ == "__main__":
    root_dat = tk.Tk()
    app_dat = AppRankingPlatosDinamico(root_dat)
    root_dat.mainloop()
