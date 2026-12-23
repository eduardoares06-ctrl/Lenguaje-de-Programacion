import tkinter as tk
from tkinter import messagebox, ttk


CTE_PALETA_PASTEL_N = {
    1: ("#FFE4EC", "#D97B9B"),   # Rosa chicle pastel
    2: ("#E8F6FF", "#6BA5CC"),   # Celeste pastel
    3: ("#F3E8FF", "#9E78C9"),   # Lavanda pastel
    4: ("#FFF3D6", "#D4A34A"),   # Durazno / mantequilla pastel
    5: ("#E6F9F0", "#4FA882"),   # Menta pastel
    6: ("#FFEAD9", "#D98A54"),   # Coral suave pastel
    7: ("#ECEEFF", "#7782D1"),   # Lila azulado pastel
    8: ("#F9E6F7", "#C46EC0"),   # Orquídea pastel
    9: ("#E6FAF8", "#4AA89F"),   # Turquesa pastel
    10: ("#FFF0F6", "#D66898"),  # Fresa pastel
}


def construir_arbol_traza(n_dat, nivel_dat=0, padre_id_dat=None, paso_ref_dat=None, eventos=None, nodos=None):
    if paso_ref_dat is None:
        paso_ref_dat = [0]
    if eventos is None:
        eventos = []
    if nodos is None:
        nodos = []

    nodo_id_dat = len(nodos)
    nodo_dat = {
        "id": nodo_id_dat,
        "n": n_dat,
        "nivel": nivel_dat,
        "padre": padre_id_dat,
        "izq": None,
        "der": None,
        "valor": None,
        "estado": "pendiente",  # pendiente | activo | resuelto
        "x": 0.0,
        "y": 0.0,
    }
    nodos.append(nodo_dat)

    paso_ref_dat[0] += 1
    sangria_dat = "  " * nivel_dat
    eventos.append({
        "paso": paso_ref_dat[0],
        "nodo_id": nodo_id_dat,
        "llamada": f"esc({n_dat})",
        "detalle": f"{sangria_dat}Llamada a esc({n_dat})",
        "explicacion": f"Se llama a esc({n_dat}) en el nivel {nivel_dat}.",
        "retorno": "Esperando...",
        "tipo": "call",
    })

    if n_dat == 1:
        nodo_dat["valor"] = 1
        paso_ref_dat[0] += 1
        eventos.append({
            "paso": paso_ref_dat[0],
            "nodo_id": nodo_id_dat,
            "llamada": f"esc({n_dat})",
            "detalle": f"{sangria_dat}Caso base n = 1 -> 1",
            "explicacion": "Caso base: esc(1) devuelve 1.",
            "retorno": "1",
            "tipo": "base",
        })
        return 1, nodo_id_dat

    if n_dat == 2:
        nodo_dat["valor"] = 2
        paso_ref_dat[0] += 1
        eventos.append({
            "paso": paso_ref_dat[0],
            "nodo_id": nodo_id_dat,
            "llamada": f"esc({n_dat})",
            "detalle": f"{sangria_dat}Caso base n = 2 -> 2",
            "explicacion": "Caso base: esc(2) devuelve 2.",
            "retorno": "2",
            "tipo": "base",
        })
        return 2, nodo_id_dat

    val_izq_dat, id_izq_dat = construir_arbol_traza(n_dat - 1, nivel_dat + 1, nodo_id_dat, paso_ref_dat, eventos, nodos)
    val_der_dat, id_der_dat = construir_arbol_traza(n_dat - 2, nivel_dat + 1, nodo_id_dat, paso_ref_dat, eventos, nodos)

    nodo_dat["izq"] = id_izq_dat
    nodo_dat["der"] = id_der_dat

    total_dat = val_izq_dat + val_der_dat
    nodo_dat["valor"] = total_dat

    paso_ref_dat[0] += 1
    eventos.append({
        "paso": paso_ref_dat[0],
        "nodo_id": nodo_id_dat,
        "llamada": f"esc({n_dat})",
        "detalle": f"{sangria_dat}esc({n_dat - 1}) + esc({n_dat - 2}) = {val_izq_dat} + {val_der_dat}",
        "explicacion": f"esc({n_dat}) suma esc({n_dat - 1}) [{val_izq_dat}] + esc({n_dat - 2}) [{val_der_dat}] = {total_dat}.",
        "retorno": str(total_dat),
        "tipo": "return",
    })
    return total_dat, nodo_id_dat


def calcular_posiciones_separadas(nodos, sep_h_dat=126, alto_nivel_dat=122, margen_x_dat=80, margen_top_dat=64):
    """
    Asigna coordenadas x e y garantizando al menos `sep_h` píxeles entre nodos
    adyacentes en cada nivel y centrando cada nodo padre entre sus hijos.
    """
    if not nodos:
        return 860, 480

    contador_hoja_dat = [0]

    def asignar_x_inorder(idx_dat):
        nd_dat = nodos[idx_dat]
        izq_dat = nd_dat["izq"]
        der_dat = nd_dat["der"]

        if izq_dat is not None:
            asignar_x_inorder(izq_dat)

        if izq_dat is None and der_dat is None:
            nd_dat["x"] = contador_hoja_dat[0] * sep_h_dat
            contador_hoja_dat[0] += 1
        elif izq_dat is not None and der_dat is not None:
            nd_dat["x"] = (nodos[izq_dat]["x"] + nodos[der_dat]["x"]) / 2.0
        elif izq_dat is not None:
            nd_dat["x"] = nodos[izq_dat]["x"]
        else:
            nd_dat["x"] = nodos[der_dat]["x"]

        if der_dat is not None:
            asignar_x_inorder(der_dat)

    asignar_x_inorder(0)

    niveles_dat = sorted(set(nd_dat["nivel"] for nd_dat in nodos))
    for niv_dat in niveles_dat:
        en_nivel_dat = sorted([nd_dat for nd_dat in nodos if nd_dat["nivel"] == niv_dat], key=lambda d_dat: d_dat["x"])
        for i_dat in range(1, len(en_nivel_dat)):
            min_x_dat = en_nivel_dat[i_dat - 1]["x"] + sep_h_dat
            if en_nivel_dat[i_dat]["x"] < min_x_dat:
                en_nivel_dat[i_dat]["x"] = min_x_dat

    for niv_dat in reversed(niveles_dat):
        for nd_dat in nodos:
            if nd_dat["nivel"] == niv_dat:
                izq_dat, der_dat = nd_dat["izq"], nd_dat["der"]
                if izq_dat is not None and der_dat is not None:
                    nd_dat["x"] = (nodos[izq_dat]["x"] + nodos[der_dat]["x"]) / 2.0
                elif izq_dat is not None:
                    nd_dat["x"] = nodos[izq_dat]["x"]
                elif der_dat is not None:
                    nd_dat["x"] = nodos[der_dat]["x"]

    for niv_dat in niveles_dat:
        en_nivel_dat = sorted([nd_dat for nd_dat in nodos if nd_dat["nivel"] == niv_dat], key=lambda d_dat: d_dat["x"])
        for i_dat in range(1, len(en_nivel_dat)):
            if en_nivel_dat[i_dat]["x"] - en_nivel_dat[i_dat - 1]["x"] < sep_h_dat:
                en_nivel_dat[i_dat]["x"] = en_nivel_dat[i_dat - 1]["x"] + sep_h_dat

    min_x_dat = min(nd_dat["x"] for nd_dat in nodos)
    for nd_dat in nodos:
        nd_dat["x"] = nd_dat["x"] - min_x_dat + margen_x_dat
        nd_dat["y"] = margen_top_dat + nd_dat["nivel"] * alto_nivel_dat

    max_x_dat = max(nd_dat["x"] for nd_dat in nodos)
    max_y_dat = max(nd_dat["y"] for nd_dat in nodos)

    ancho_total_dat = int(max_x_dat + margen_x_dat + 40)
    alto_total_dat = int(max_y_dat + 92)
    return ancho_total_dat, alto_total_dat


class AppEscaleraFemenina:
    def __init__(self, root_dat):
        self.root = root_dat
        self.root.title("Escalera Recursiva esc(n) — Arrastrar, Zoom y Colores Pastel")
        self.root.geometry("1260x780")
        self.root.minsize(1000, 650)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#D94E86"
        self.accent_dark = "#8E2452"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.eventos = []
        self.nodos = []
        self.ancho_arbol = 860
        self.alto_arbol = 480
        self.indice_paso = -1
        self.auto_job = None
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4

        # Desplazamiento libre con el mouse (pan)
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last_x = None
        self._drag_last_y = None
        self._arrastrando = False

        self._configurar_estilos()
        self._construir_ui()
        self.generar_traza(n_inicial=6)

    def _configurar_estilos(self):
        style = ttk.Style()
        style.theme_use("clam")

        style.configure(
            "Rosa.TButton",
            background=self.accent,
            foreground="#FFFFFF",
            font=("Segoe UI", 10, "bold"),
            padding=(12, 6),
            borderwidth=0,
        )
        style.map("Rosa.TButton", background=[("active", self.accent_dark)])

        style.configure(
            "Suave.TButton",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
            padding=(10, 6),
            borderwidth=1,
            relief="solid",
        )
        style.map("Suave.TButton", background=[("active", "#F8CFE0")])

        style.configure(
            "Traza.Treeview",
            background="#FFFFFF",
            foreground=self.text_main,
            fieldbackground="#FFFFFF",
            rowheight=27,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        header_dat = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        header_dat.pack(fill="x")

        tk.Label(
            header_dat,
            text="✨ Función Recursiva esc(n) — Mover, Zoom y Colores Pastel",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            header_dat,
            text="Resultado: —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        controls_dat = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        controls_dat.pack(fill="x")

        tk.Label(
            controls_dat,
            text="Valor de n (1–10):",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="6")
        spin_dat = tk.Spinbox(
            controls_dat,
            from_=1,
            to=10,
            width=5,
            textvariable=self.var_n,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
        )
        spin_dat.pack(side="left", padx=(8, 12))

        ttk.Button(controls_dat, text="Generar", style="Rosa.TButton", command=self.on_generar).pack(side="left", padx=4)
        ttk.Button(controls_dat, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=4)
        ttk.Button(controls_dat, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=4)
        self.btn_auto = ttk.Button(controls_dat, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=4)
        ttk.Button(controls_dat, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=4)

        self.btn_zoom = ttk.Button(controls_dat, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista_canvas)
        self.btn_zoom.pack(side="left", padx=(10, 4))

        self.lbl_paso = tk.Label(
            controls_dat,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        body_dat = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        body_dat.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        left_card_dat = tk.Frame(body_dat, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        body_dat.add(left_card_dat, stretch="always", minsize=560)

        top_left_dat = tk.Frame(left_card_dat, bg=self.bg_card, padx=12, pady=8)
        top_left_dat.pack(fill="x")

        tk.Label(
            top_left_dat,
            text="🌸 Árbol Pastel (Arrastra para mover · Rueda para zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        leyenda_dat = tk.Frame(top_left_dat, bg=self.bg_card)
        leyenda_dat.pack(side="right")
        self._agregar_muestra_pastel(leyenda_dat, 1, "n=1")
        self._agregar_muestra_pastel(leyenda_dat, 2, "n=2")
        self._agregar_muestra_pastel(leyenda_dat, 3, "n=3")
        self._agregar_muestra_pastel(leyenda_dat, 4, "n=4")
        self._agregar_muestra_pastel(leyenda_dat, 5, "n=5")
        self._agregar_muestra_pastel(leyenda_dat, 6, "n≥6")

        canvas_wrap_dat = tk.Frame(left_card_dat, bg=self.bg_card)
        canvas_wrap_dat.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(canvas_wrap_dat, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        scroll_x_dat = ttk.Scrollbar(canvas_wrap_dat, orient="horizontal", command=self._on_scroll_x)
        scroll_y_dat = ttk.Scrollbar(canvas_wrap_dat, orient="vertical", command=self._on_scroll_y)
        self.canvas.configure(xscrollcommand=scroll_x_dat.set, yscrollcommand=scroll_y_dat.set)

        scroll_y_dat.pack(side="right", fill="y")
        scroll_x_dat.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_arbol(self._id_nodo_enfocado()))
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda e_dat: self._aplicar_zoom(1.12, e_dat.x, e_dat.y))
        self.canvas.bind("<Button-5>", lambda e_dat: self._aplicar_zoom(1 / 1.12, e_dat.x, e_dat.y))

        # Arrastrar con clic izquierdo o clic central
        for seq_press_dat in ("<ButtonPress-1>", "<ButtonPress-2>"):
            self.canvas.bind(seq_press_dat, self._on_drag_start)
        for seq_motion_dat in ("<B1-Motion>", "<B2-Motion>"):
            self.canvas.bind(seq_motion_dat, self._on_drag_move)
        for seq_release_dat in ("<ButtonRelease-1>", "<ButtonRelease-2>"):
            self.canvas.bind(seq_release_dat, self._on_drag_end)

        self.lbl_explicacion = tk.Label(
            left_card_dat,
            text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        right_panel_dat = tk.Frame(body_dat, bg=self.bg_main)
        body_dat.add(right_panel_dat, stretch="never", minsize=400)

        reglas_card_dat = tk.Frame(
            right_panel_dat,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        reglas_card_dat.pack(fill="x", pady=(0, 10))

        tk.Label(
            reglas_card_dat,
            text="Definición esc(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            reglas_card_dat,
            text="• n == 1 → 1  (caso base)\n• n == 2 → 2  (caso base)\n• n > 2  → esc(n - 1) + esc(n - 2)",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        tabla_card_dat = tk.Frame(right_panel_dat, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        tabla_card_dat.pack(fill="both", expand=True)

        tk.Label(
            tabla_card_dat,
            text="📋 Tabla de Prueba de Escritorio",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        cols_dat = ("paso", "llamada", "detalle", "retorno")
        self.tree = ttk.Treeview(tabla_card_dat, columns=cols_dat, show="headings", style="Traza.Treeview")
        self.tree.heading("paso", text="#")
        self.tree.heading("llamada", text="Llamada")
        self.tree.heading("detalle", text="Operación / Nivel")
        self.tree.heading("retorno", text="Retorno")

        self.tree.column("paso", width=40, anchor="center")
        self.tree.column("llamada", width=74, anchor="center")
        self.tree.column("detalle", width=195, anchor="w")
        self.tree.column("retorno", width=85, anchor="center")

        tree_scroll_dat = ttk.Scrollbar(tabla_card_dat, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll_dat.set)
        tree_scroll_dat.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _agregar_muestra_pastel(self, parent_dat, n_clave_dat, texto_dat):
        fill, border_dat = CTE_PALETA_PASTEL_N[n_clave_dat]
        item_dat = tk.Frame(parent_dat, bg=self.bg_card)
        item_dat.pack(side="left", padx=4)
        c_dat = tk.Canvas(item_dat, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        c_dat.pack(side="left", padx=(0, 2))
        c_dat.create_rectangle(1, 1, 11, 11, fill=fill, outline=border_dat, width=1.5)
        tk.Label(item_dat, text=texto_dat, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def _on_drag_start(self, event_dat):
        self._drag_last_x = event_dat.x
        self._drag_last_y = event_dat.y
        self._arrastrando = True
        self.canvas.configure(cursor="hand2")

    def _on_drag_move(self, event_dat):
        if not self._arrastrando or self._drag_last_x is None or self._drag_last_y is None:
            return
        dx_dat = event_dat.x - self._drag_last_x
        dy_dat = event_dat.y - self._drag_last_y
        self._drag_last_x = event_dat.x
        self._drag_last_y = event_dat.y
        self.pan_x += dx_dat
        self.pan_y += dy_dat
        self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_drag_end(self, _event):
        self._arrastrando = False
        self._drag_last_x = None
        self._drag_last_y = None
        self.canvas.configure(cursor="fleur")

    def _on_scroll_x(self, *args_dat):
        if args_dat[0] == "moveto":
            frac_dat = float(args_dat[1])
            cw_dat = max(1.0, float(self.canvas.winfo_width()))
            total_w_dat = max(cw_dat, self.ancho_arbol * self.zoom)
            self.pan_x = -frac_dat * max(0.0, total_w_dat - cw_dat)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif args_dat[0] == "scroll":
            paso_dat = float(args_dat[1]) * (90.0 if args_dat[2] == "units" else 260.0)
            self.pan_x -= paso_dat
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_scroll_y(self, *args_dat):
        if args_dat[0] == "moveto":
            frac_dat = float(args_dat[1])
            ch_dat = max(1.0, float(self.canvas.winfo_height()))
            total_h_dat = max(ch_dat, self.alto_arbol * self.zoom)
            self.pan_y = -frac_dat * max(0.0, total_h_dat - ch_dat)
            self._dibujar_arbol(self._id_nodo_enfocado())
        elif args_dat[0] == "scroll":
            paso_dat = float(args_dat[1]) * (90.0 if args_dat[2] == "units" else 260.0)
            self.pan_y -= paso_dat
            self._dibujar_arbol(self._id_nodo_enfocado())

    def _on_mousewheel(self, event_dat):
        if event_dat.delta > 0:
            self._aplicar_zoom(1.12, event_dat.x, event_dat.y)
        elif event_dat.delta < 0:
            self._aplicar_zoom(1 / 1.12, event_dat.x, event_dat.y)

    def _aplicar_zoom(self, factor_dat, cx_screen_dat=None, cy_screen_dat=None):
        nuevo_zoom_dat = max(self.zoom_min, min(self.zoom_max, self.zoom * factor_dat))
        if abs(nuevo_zoom_dat - self.zoom) < 1e-4:
            return

        if cx_screen_dat is not None and cy_screen_dat is not None:
            ratio_dat = nuevo_zoom_dat / self.zoom
            # Ajustar pan_x / pan_y para que el punto bajo el cursor permanezca fijo
            self.pan_x = cx_screen_dat - (cx_screen_dat - self.pan_x) * ratio_dat
            self.pan_y = cy_screen_dat - (cy_screen_dat - self.pan_y) * ratio_dat

        self.zoom = nuevo_zoom_dat
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def resetear_vista_canvas(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_arbol(self._id_nodo_enfocado())

    def on_generar(self):
        self._detener_auto()
        try:
            n_dat = int(self.var_n.get())
        except ValueError:
            messagebox.showwarning("Valor inválido", "Ingresa un número entero entre 1 y 10.")
            return

        if not (1 <= n_dat <= 10):
            messagebox.showwarning("Fuera de rango", "Ingresa un valor de n entre 1 y 10.")
            return

        self.pan_x = 0.0
        self.pan_y = 0.0
        self.generar_traza(n_dat)

    def generar_traza(self, n_inicial):
        self.eventos = []
        self.nodos = []
        resultado_final_dat, _ = construir_arbol_traza(n_inicial, eventos=self.eventos, nodos=self.nodos)
        self.ancho_arbol, self.alto_arbol = calcular_posiciones_separadas(self.nodos)

        self.lbl_resultado.config(text=f"Resultado esc({n_inicial}) = {resultado_final_dat}")

        for item_dat in self.tree.get_children():
            self.tree.delete(item_dat)

        for ev_dat in self.eventos:
            self.tree.insert(
                "",
                "end",
                iid=str(ev_dat["paso"]),
                values=(ev_dat["paso"], ev_dat["llamada"], ev_dat["detalle"], ev_dat["retorno"]),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _reset_estados_nodos(self):
        for nd_dat in self.nodos:
            nd_dat["estado"] = "pendiente"

    def _id_nodo_enfocado(self):
        if 0 <= self.indice_paso < len(self.eventos):
            return self.eventos[self.indice_paso]["nodo_id"]
        return None

    def _actualizar_vista(self):
        self._reset_estados_nodos()

        for i_dat in range(self.indice_paso + 1):
            ev_dat = self.eventos[i_dat]
            nd_dat = self.nodos[ev_dat["nodo_id"]]
            if ev_dat["tipo"] in ("base", "return"):
                nd_dat["estado"] = "resuelto"
            elif nd_dat["estado"] != "resuelto":
                nd_dat["estado"] = "activo"

        total_pasos_dat = len(self.eventos)
        actual_num_dat = self.indice_paso + 1
        self.lbl_paso.config(text=f"Paso {actual_num_dat} / {total_pasos_dat}")

        if 0 <= self.indice_paso < total_pasos_dat:
            ev_actual_dat = self.eventos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {ev_actual_dat['paso']}: {ev_actual_dat['explicacion']}")
            iid = str(ev_actual_dat["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Arrastra con el mouse para mover el árbol, usa la rueda para zoom o presiona 'Siguiente ▶'."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_arbol(self._id_nodo_enfocado())

    def _colores_nodo_pastel(self, nd_dat, es_enfocado_dat):
        fill_pastel_dat, border_pastel_dat = CTE_PALETA_PASTEL_N.get(nd_dat["n"], ("#FDE8EF", "#C96A92"))

        if es_enfocado_dat:
            return fill_pastel_dat, self.accent_dark, max(2.0, 3.5 * self.zoom)
        if nd_dat["estado"] == "pendiente":
            return "#FFFDFE", border_pastel_dat, max(1.0, 1.5 * self.zoom)
        return fill_pastel_dat, border_pastel_dat, max(1.2, 2.2 * self.zoom)

    def _dibujar_caja_nodo(self, x_dat, y_dat, w_dat, h_dat, fill, outline, width):
        r_dat = max(4.0, 10.0 * self.zoom)
        x0_dat, y0_dat, x1_dat, y1_dat = x_dat - w_dat / 2, y_dat - h_dat / 2, x_dat + w_dat / 2, y_dat + h_dat / 2
        puntos_dat = [
            x0_dat + r_dat, y0_dat,
            x1_dat - r_dat, y0_dat,
            x1_dat, y0_dat,
            x1_dat, y0_dat + r_dat,
            x1_dat, y1_dat - r_dat,
            x1_dat, y1_dat,
            x1_dat - r_dat, y1_dat,
            x0_dat + r_dat, y1_dat,
            x0_dat, y1_dat,
            x0_dat, y1_dat - r_dat,
            x0_dat, y0_dat + r_dat,
            x0_dat, y0_dat,
        ]
        self.canvas.create_polygon(puntos_dat, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_arbol(self, id_enfocado_dat):
        self.canvas.delete("all")
        if not self.nodos:
            return

        z_dat = self.zoom
        cw_dat = max(1.0, float(self.canvas.winfo_width()))
        ch_dat = max(1.0, float(self.canvas.winfo_height()))
        ancho_escalado_dat = self.ancho_arbol * z_dat
        alto_escalado_dat = self.alto_arbol * z_dat

        base_center_x_dat = max(0.0, (cw_dat - ancho_escalado_dat) / 2.0)
        ox_dat = base_center_x_dat + self.pan_x
        oy_dat = self.pan_y

        tam_nivel_dat = max(6, int(round(8 * z_dat)))
        niveles_dat = sorted(set(nd_dat["nivel"] for nd_dat in self.nodos))
        for niv_dat in niveles_dat:
            y_niv_dat = next(nd_dat["y"] for nd_dat in self.nodos if nd_dat["nivel"] == niv_dat) * z_dat + oy_dat
            self.canvas.create_line(
                ox_dat + 14 * z_dat,
                y_niv_dat,
                ox_dat + ancho_escalado_dat - 14 * z_dat,
                y_niv_dat,
                fill="#FCEEF3",
                dash=(4, 4),
            )
            self.canvas.create_text(
                ox_dat + 18 * z_dat,
                y_niv_dat - 18 * z_dat,
                text=f"Nivel {niv_dat}",
                anchor="w",
                fill="#C288A3",
                font=("Segoe UI", tam_nivel_dat, "bold"),
            )

        caja_w_dat, caja_h_dat = 72 * z_dat, 46 * z_dat
        tam_titulo_dat = max(7, int(round(9 * z_dat)))
        tam_sub_dat = max(6, int(round(8 * z_dat)))
        tam_rama_dat = max(6, int(round(8 * z_dat)))

        for nd_dat in self.nodos:
            px_dat, py_dat = nd_dat["x"] * z_dat + ox_dat, nd_dat["y"] * z_dat + oy_dat
            _, border_padre_dat = CTE_PALETA_PASTEL_N.get(nd_dat["n"], ("#FDE8EF", "#C96A92"))
            for etiqueta_rama_dat, h_idx_dat in (("n-1", nd_dat["izq"]), ("n-2", nd_dat["der"])):
                if h_idx_dat is not None:
                    hijo_dat = self.nodos[h_idx_dat]
                    hx_dat, hy_dat = hijo_dat["x"] * z_dat + ox_dat, hijo_dat["y"] * z_dat + oy_dat
                    activa_dat = hijo_dat["estado"] != "pendiente"
                    _, border_hijo_dat = CTE_PALETA_PASTEL_N.get(hijo_dat["n"], ("#FDE8EF", "#C96A92"))
                    color_linea_dat = border_hijo_dat if activa_dat else "#E8C8D5"
                    grosor_dat = max(1.0, (2.4 if activa_dat else 1.4) * z_dat)

                    y_inicio_dat = py_dat + caja_h_dat / 2
                    y_fin_dat = hy_dat - caja_h_dat / 2
                    self.canvas.create_line(px_dat, y_inicio_dat, hx_dat, y_fin_dat, fill=color_linea_dat, width=grosor_dat)

                    mx_dat = px_dat + (hx_dat - px_dat) * 0.42 + (-18 if etiqueta_rama_dat == "n-1" else 18) * z_dat
                    my_dat = y_inicio_dat + (y_fin_dat - y_inicio_dat) * 0.42
                    self.canvas.create_text(
                        mx_dat,
                        my_dat,
                        text=etiqueta_rama_dat,
                        fill=border_padre_dat if activa_dat else "#B68DA1",
                        font=("Segoe UI", tam_rama_dat, "bold"),
                    )

        for nd_dat in self.nodos:
            x_dat, y_dat = nd_dat["x"] * z_dat + ox_dat, nd_dat["y"] * z_dat + oy_dat
            fill_c_dat, outline_c_dat, grosor_dat = self._colores_nodo_pastel(nd_dat, nd_dat["id"] == id_enfocado_dat)
            self._dibujar_caja_nodo(x_dat, y_dat, caja_w_dat, caja_h_dat, fill_c_dat, outline_c_dat, grosor_dat)

            self.canvas.create_text(
                x_dat,
                y_dat - 9 * z_dat,
                text=f"esc({nd_dat['n']})",
                fill=self.text_main,
                font=("Segoe UI", tam_titulo_dat, "bold"),
            )

            subtexto_dat = f"= {nd_dat['valor']}" if nd_dat["estado"] == "resuelto" else ("base" if nd_dat["n"] in (1, 2) else "?")
            color_sub_dat = self.accent_dark if nd_dat["estado"] == "resuelto" else self.text_muted
            self.canvas.create_text(
                x_dat,
                y_dat + 10 * z_dat,
                text=subtexto_dat,
                fill=color_sub_dat,
                font=("Segoe UI", tam_sub_dat, "bold"),
            )

        # Sincronizar barras de desplazamiento con el desplazamiento actual
        bbox_dat = self.canvas.bbox("all")
        if bbox_dat:
            x0_dat, y0_dat, x1_dat, y1_dat = bbox_dat
            pad_x_dat = max(80.0, cw_dat * 0.5)
            pad_y_dat = max(80.0, ch_dat * 0.5)
            rx0_dat = min(x0_dat - pad_x_dat, 0.0)
            ry0_dat = min(y0_dat - pad_y_dat, 0.0)
            rx1_dat = max(x1_dat + pad_x_dat, cw_dat)
            ry1_dat = max(y1_dat + pad_y_dat, ch_dat)
            self.canvas.configure(scrollregion=(rx0_dat, ry0_dat, rx1_dat, ry1_dat))

    def paso_siguiente(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.indice_paso += 1
            self._actualizar_vista()
        else:
            self._detener_auto()

    def paso_anterior(self):
        self._detener_auto()
        if self.indice_paso >= 0:
            self.indice_paso -= 1
            self._actualizar_vista()

    def reiniciar_pasos(self):
        self._detener_auto()
        self.indice_paso = -1
        self._actualizar_vista()

    def toggle_auto(self):
        if self.auto_job is not None:
            self._detener_auto()
        else:
            if self.indice_paso >= len(self.eventos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.eventos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(650, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    root_dat = tk.Tk()
    app_dat = AppEscaleraFemenina(root_dat)
    root_dat.mainloop()
