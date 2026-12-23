import tkinter as tk
from tkinter import messagebox, ttk


CTE_PALETA_NODOS = {
    "base": ("#E7F8F1", "#3E9E7E"),       # Menta pastel para caso base (n < 10)
    "interna": ("#F3E8FF", "#9E78C9"),    # Lavanda pastel para S(n / 10)
    "externa": ("#FFE4EC", "#D96B94"),    # Rosa pastel para S(interno + residuo)
    "raiz": ("#FFF0D9", "#D49B42"),       # Durazno pastel para llamada inicial
}


def generar_traza_s(n_dat):
    """
    Genera los pasos de la prueba de escritorio y los nodos visuales para S(n):
      - Si n < 10: devuelve n
      - Si n >= 10: evalúa S(S(n / 10) + (n % 10))
    """
    pasos_dat = []
    nodos_dat = []
    contador_paso_dat = [0]

    def recorrer(valor_n_dat, nivel=0, padre_id=None, rol="raiz", origen_suma=""):
        contador_paso_dat[0] += 1
        num_paso_dat = contador_paso_dat[0]
        nodo_id_dat = len(nodos_dat)

        llamada_str_dat = f"S({valor_n_dat})"
        if origen_suma:
            llamada_str_dat += f" <- {origen_suma}"

        nodo_dat = {
            "id": nodo_id_dat,
            "n": valor_n_dat,
            "paso_aparicion": num_paso_dat,
            "nivel": nivel,
            "padre": padre_id,
            "hijos": [],  # lista de (etiqueta_rama, id_hijo)
            "rol": "base" if valor_n_dat < 10 else rol,
            "resultado": None,
            "estado": "pendiente",  # pendiente | activo | resuelto
            "x": 0.0,
            "y": 0.0,
        }
        nodos_dat.append(nodo_dat)

        if padre_id is not None:
            nodos_dat[padre_id]["hijos"].append((origen_suma if origen_suma else "n / 10", nodo_id_dat))

        if valor_n_dat < 10:
            nodo_dat["resultado"] = valor_n_dat
            pasos_dat.append({
                "paso": num_paso_dat,
                "nodo_id": nodo_id_dat,
                "llamada": llamada_str_dat,
                "menor_10": "Sí",
                "div_10": "—",
                "mod_10": "—",
                "que_hace": f"Devuelve {valor_n_dat}",
                "explicacion": f"Como {valor_n_dat} < 10, se cumple el caso base y S({valor_n_dat}) devuelve {valor_n_dat}.",
                "resultado": str(valor_n_dat),
                "tipo": "base",
            })
            return valor_n_dat, nodo_id_dat

        cociente_dat = valor_n_dat // 10
        residuo_dat = valor_n_dat % 10
        que_hace_dat = f"S(S({cociente_dat}) + {residuo_dat}) -> primero se resuelve lo de adentro: S({cociente_dat})"

        pasos_dat.append({
            "paso": num_paso_dat,
            "nodo_id": nodo_id_dat,
            "llamada": llamada_str_dat,
            "menor_10": "No",
            "div_10": str(cociente_dat),
            "mod_10": str(residuo_dat),
            "que_hace": que_hace_dat,
            "explicacion": (
                f"En S({valor_n_dat}): {valor_n_dat} / 10 = {cociente_dat} y {valor_n_dat} % 10 = {residuo_dat}. "
                f"Primero se evalúa la llamada interna S({cociente_dat})."
            ),
            "resultado": "Esperar",
            "tipo": "call",
        })

        # 1) Resolver llamada recursiva interna S(n / 10)
        val_interno_dat, _ = recorrer(cociente_dat, nivel + 1, nodo_id_dat, rol="interna", origen_suma="")

        # 2) Resolver llamada externa S(val_interno + residuo)
        suma_externa_dat = val_interno_dat + residuo_dat
        etiqueta_dat = f"{val_interno_dat} + {residuo_dat}"
        val_final_dat, _ = recorrer(suma_externa_dat, nivel + 1, nodo_id_dat, rol="externa", origen_suma=etiqueta_dat)

        nodo_dat["resultado"] = val_final_dat
        return val_final_dat, nodo_id_dat

    resultado_total_dat, _ = recorrer(n_dat, nivel=0, padre_id=None, rol="raiz", origen_suma="")
    return resultado_total_dat, pasos_dat, nodos_dat


def calcular_layout_ordenado(nodos_dat, sep_h_dat=150, alto_nivel_dat=128, margen_x_dat=90, margen_top_dat=70):
    """
    Ordena los nodos sin encimarse: coloca hojas en orden con separación amplia
    y centra cada nodo padre entre sus hijos.
    """
    if not nodos_dat:
        return 820, 460

    hoja_idx_dat = [0]

    def asignar_x(idx_dat):
        nd_dat = nodos_dat[idx_dat]
        hijos_ids_dat = [h_id_dat for _, h_id_dat in nd_dat["hijos"]]

        if not hijos_ids_dat:
            nd_dat["x"] = hoja_idx_dat[0] * sep_h_dat
            hoja_idx_dat[0] += 1
            return

        for h_id_dat in hijos_ids_dat:
            asignar_x(h_id_dat)

        nd_dat["x"] = sum(nodos_dat[h_id_dat]["x"] for h_id_dat in hijos_ids_dat) / len(hijos_ids_dat)

    asignar_x(0)

    niveles_dat = sorted(set(nd_dat["nivel"] for nd_dat in nodos_dat))
    for niv_dat in niveles_dat:
        en_niv_dat = sorted([nd_dat for nd_dat in nodos_dat if nd_dat["nivel"] == niv_dat], key=lambda d_dat: d_dat["x"])
        for i_dat in range(1, len(en_niv_dat)):
            if en_niv_dat[i_dat]["x"] - en_niv_dat[i_dat - 1]["x"] < sep_h_dat:
                en_niv_dat[i_dat]["x"] = en_niv_dat[i_dat - 1]["x"] + sep_h_dat

    for niv_dat in reversed(niveles_dat):
        for nd_dat in nodos_dat:
            if nd_dat["nivel"] == niv_dat and nd_dat["hijos"]:
                hijos_ids_dat = [h_id_dat for _, h_id_dat in nd_dat["hijos"]]
                nd_dat["x"] = sum(nodos_dat[h_id_dat]["x"] for h_id_dat in hijos_ids_dat) / len(hijos_ids_dat)

    for niv_dat in niveles_dat:
        en_niv_dat = sorted([nd_dat for nd_dat in nodos_dat if nd_dat["nivel"] == niv_dat], key=lambda d_dat: d_dat["x"])
        for i_dat in range(1, len(en_niv_dat)):
            if en_niv_dat[i_dat]["x"] - en_niv_dat[i_dat - 1]["x"] < sep_h_dat:
                en_niv_dat[i_dat]["x"] = en_niv_dat[i_dat - 1]["x"] + sep_h_dat

    min_x_dat = min(nd_dat["x"] for nd_dat in nodos_dat)
    for nd_dat in nodos_dat:
        nd_dat["x"] = nd_dat["x"] - min_x_dat + margen_x_dat
        nd_dat["y"] = margen_top_dat + nd_dat["nivel"] * alto_nivel_dat

    max_x_dat = max(nd_dat["x"] for nd_dat in nodos_dat)
    max_y_dat = max(nd_dat["y"] for nd_dat in nodos_dat)

    return int(max_x_dat + margen_x_dat + 40), int(max_y_dat + 95)


class AppRecursionAnidadaS:
    def __init__(self, root_dat):
        self.root = root_dat
        self.root.title("✨ Recursión Anidada S(n) — Prueba de Escritorio Interactiva")
        self.root.geometry("1320x800")
        self.root.minsize(1040, 660)

        # Paleta femenina cálida
        self.bg_main = "#FFF6F9"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDE8EF"
        self.bg_banner = "#FDF0F5"
        self.accent = "#C84B7E"
        self.accent_dark = "#7D1E48"
        self.text_main = "#4A2336"
        self.text_muted = "#8A5A70"

        self.root.configure(bg=self.bg_main)

        self.pasos = []
        self.nodos = []
        self.ancho_arbol = 820
        self.alto_arbol = 460
        self.indice_paso = -1
        self.auto_job = None

        # Zoom y desplazamiento con mouse
        self.zoom = 1.0
        self.zoom_min = 0.35
        self.zoom_max = 2.4
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._drag_last = None

        self._configurar_estilos()
        self._construir_ui()
        self.cargar_numero(789)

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
            rowheight=28,
            font=("Segoe UI", 9),
        )
        style.configure(
            "Traza.Treeview.Heading",
            background="#B97A95",
            foreground="#FFFFFF",
            font=("Segoe UI", 9, "bold"),
        )
        style.map(
            "Traza.Treeview",
            background=[("selected", "#FAD2E1")],
            foreground=[("selected", self.accent_dark)],
        )

    def _construir_ui(self):
        # Encabezado
        header_dat = tk.Frame(self.root, bg=self.bg_soft, padx=20, pady=12)
        header_dat.pack(fill="x")

        tk.Label(
            header_dat,
            text="🌷 Recursión Anidada S(n) — Prueba de Escritorio Detallada",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 15, "bold"),
        ).pack(side="left")

        self.lbl_resultado = tk.Label(
            header_dat,
            text="Resultado S(789) = —",
            bg="#FFFFFF",
            fg=self.accent,
            font=("Segoe UI", 12, "bold"),
            padx=14,
            pady=4,
            highlightbackground="#F3B8CE",
            highlightthickness=1,
        )
        self.lbl_resultado.pack(side="right")

        # Barra de controles
        controls_dat = tk.Frame(self.root, bg=self.bg_main, padx=20, pady=10)
        controls_dat.pack(fill="x")

        tk.Label(
            controls_dat,
            text="Número n:",
            bg=self.bg_main,
            fg=self.text_main,
            font=("Segoe UI", 10, "bold"),
        ).pack(side="left")

        self.var_n = tk.StringVar(value="789")
        entry_n_dat = tk.Entry(
            controls_dat,
            textvariable=self.var_n,
            width=9,
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg=self.accent_dark,
            justify="center",
            highlightbackground="#E6B8CA",
            highlightthickness=1,
        )
        entry_n_dat.pack(side="left", padx=(6, 8))
        entry_n_dat.bind("<Return>", lambda _e: self.on_calcular())

        ttk.Button(controls_dat, text="Calcular", style="Rosa.TButton", command=self.on_calcular).pack(side="left", padx=3)
        ttk.Button(controls_dat, text="Ejemplo 789", style="Suave.TButton", command=lambda: self.cargar_numero(789)).pack(side="left", padx=3)
        ttk.Button(controls_dat, text="◀ Anterior", style="Suave.TButton", command=self.paso_anterior).pack(side="left", padx=3)
        ttk.Button(controls_dat, text="Siguiente ▶", style="Suave.TButton", command=self.paso_siguiente).pack(side="left", padx=3)
        self.btn_auto = ttk.Button(controls_dat, text="▶ Auto", style="Suave.TButton", command=self.toggle_auto)
        self.btn_auto.pack(side="left", padx=3)
        ttk.Button(controls_dat, text="Reiniciar", style="Suave.TButton", command=self.reiniciar_pasos).pack(side="left", padx=3)
        self.btn_zoom = ttk.Button(controls_dat, text="🔍 100%", style="Suave.TButton", command=self.resetear_vista)
        self.btn_zoom.pack(side="left", padx=(8, 3))

        self.lbl_paso = tk.Label(
            controls_dat,
            text="Paso 0 / 0",
            bg=self.bg_main,
            fg=self.text_muted,
            font=("Segoe UI", 10, "bold"),
        )
        self.lbl_paso.pack(side="right")

        # Cuerpo principal dividido
        body_dat = tk.PanedWindow(self.root, orient="horizontal", bg=self.bg_main, sashwidth=6, sashrelief="flat")
        body_dat.pack(fill="both", expand=True, padx=16, pady=(0, 14))

        # Izquierda: Diagrama visual de llamadas anidadas
        left_card_dat = tk.Frame(body_dat, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        body_dat.add(left_card_dat, stretch="always", minsize=460)

        top_left_dat = tk.Frame(left_card_dat, bg=self.bg_card, padx=12, pady=8)
        top_left_dat.pack(fill="x")

        tk.Label(
            top_left_dat,
            text="🌸 Flujo Visual de Llamadas Anidadas (Arrastra · Zoom)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
        ).pack(side="left")

        leyenda_dat = tk.Frame(top_left_dat, bg=self.bg_card)
        leyenda_dat.pack(side="right")
        self._badge(leyenda_dat, "raiz", "Inicial")
        self._badge(leyenda_dat, "interna", "Interna")
        self._badge(leyenda_dat, "externa", "Externa")
        self._badge(leyenda_dat, "base", "Base (<10)")

        canvas_wrap_dat = tk.Frame(left_card_dat, bg=self.bg_card)
        canvas_wrap_dat.pack(fill="both", expand=True, padx=8, pady=(0, 6))

        self.canvas = tk.Canvas(canvas_wrap_dat, bg="#FFFBFD", highlightthickness=0, cursor="fleur")
        scroll_x_dat = ttk.Scrollbar(canvas_wrap_dat, orient="horizontal", command=self._scroll_x)
        scroll_y_dat = ttk.Scrollbar(canvas_wrap_dat, orient="vertical", command=self._scroll_y)
        self.canvas.configure(xscrollcommand=scroll_x_dat.set, yscrollcommand=scroll_y_dat.set)

        scroll_y_dat.pack(side="right", fill="y")
        scroll_x_dat.pack(side="bottom", fill="x")
        self.canvas.pack(side="left", fill="both", expand=True)

        self.canvas.bind("<Configure>", lambda _e: self._dibujar_diagrama())
        self.canvas.bind("<MouseWheel>", self._on_mousewheel)
        self.canvas.bind("<Button-4>", lambda e_dat: self._aplicar_zoom(1.12, e_dat.x, e_dat.y))
        self.canvas.bind("<Button-5>", lambda e_dat: self._aplicar_zoom(1 / 1.12, e_dat.x, e_dat.y))
        self.canvas.bind("<ButtonPress-1>", self._drag_start)
        self.canvas.bind("<B1-Motion>", self._drag_move)
        self.canvas.bind("<ButtonRelease-1>", self._drag_end)

        self.lbl_explicacion = tk.Label(
            left_card_dat,
            text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera.",
            bg=self.bg_banner,
            fg=self.accent_dark,
            font=("Segoe UI", 9, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        )
        self.lbl_explicacion.pack(fill="x", padx=8, pady=(0, 8))

        # Derecha: Regla matemática + Tabla de prueba de escritorio
        right_panel_dat = tk.Frame(body_dat, bg=self.bg_main)
        body_dat.add(right_panel_dat, stretch="never", minsize=560)

        regla_card_dat = tk.Frame(
            right_panel_dat,
            bg=self.bg_soft,
            highlightbackground="#F4C7D8",
            highlightthickness=1,
            padx=12,
            pady=8,
        )
        regla_card_dat.pack(fill="x", pady=(0, 10))

        tk.Label(
            regla_card_dat,
            text="Definición recursiva anidada S(n):",
            bg=self.bg_soft,
            fg=self.accent_dark,
            font=("Segoe UI", 10, "bold"),
        ).pack(anchor="w")
        tk.Label(
            regla_card_dat,
            text="• S(n) = n                 si n < 10\n• S(n) = S(S(n / 10) + (n % 10))   si n ≥ 10",
            bg=self.bg_soft,
            fg=self.text_main,
            font=("Consolas", 9),
            justify="left",
        ).pack(anchor="w", pady=(2, 0))

        tabla_card_dat = tk.Frame(right_panel_dat, bg=self.bg_card, highlightbackground="#F4C7D8", highlightthickness=1)
        tabla_card_dat.pack(fill="both", expand=True)

        tk.Label(
            tabla_card_dat,
            text="📋 Prueba de Escritorio (Paso a Paso)",
            bg=self.bg_card,
            fg=self.accent_dark,
            font=("Segoe UI", 11, "bold"),
            anchor="w",
            padx=12,
            pady=8,
        ).pack(fill="x")

        cols_dat = ("paso", "llamada", "menor_10", "div_10", "mod_10", "que_hace", "resultado")
        self.tree = ttk.Treeview(tabla_card_dat, columns=cols_dat, show="headings", style="Traza.Treeview")

        encabezados_dat = {
            "paso": ("Paso", 46, "center"),
            "llamada": ("Llamada", 118, "center"),
            "menor_10": ("¿n < 10?", 68, "center"),
            "div_10": ("n / 10", 60, "center"),
            "mod_10": ("n % 10", 60, "center"),
            "que_hace": ("¿Qué hace?", 255, "w"),
            "resultado": ("Resultado", 76, "center"),
        }

        for col_dat, (texto_dat, ancho_dat, ancla_dat) in encabezados_dat.items():
            self.tree.heading(col_dat, text=texto_dat)
            self.tree.column(col_dat, width=ancho_dat, anchor=ancla_dat)

        tree_scroll_dat = ttk.Scrollbar(tabla_card_dat, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=tree_scroll_dat.set)
        tree_scroll_dat.pack(side="right", fill="y")
        self.tree.pack(side="left", fill="both", expand=True, padx=(8, 0), pady=(0, 8))

    def _badge(self, parent_dat, rol, texto_dat):
        fill, border_dat = CTE_PALETA_NODOS[rol]
        item_dat = tk.Frame(parent_dat, bg=self.bg_card)
        item_dat.pack(side="left", padx=4)
        c_dat = tk.Canvas(item_dat, width=12, height=12, bg=self.bg_card, highlightthickness=0)
        c_dat.pack(side="left", padx=(0, 2))
        c_dat.create_rectangle(1, 1, 11, 11, fill=fill, outline=border_dat, width=1.5)
        tk.Label(item_dat, text=texto_dat, bg=self.bg_card, fg=self.text_muted, font=("Segoe UI", 8, "bold")).pack(side="left")

    def on_calcular(self):
        self._detener_auto()
        texto_dat = self.var_n.get().strip()
        try:
            n_dat = int(texto_dat)
        except ValueError:
            messagebox.showwarning("Entrada inválida", "Ingresa un número entero positivo (por ejemplo, 789).")
            return

        if n_dat < 0:
            messagebox.showwarning("Número negativo", "Ingresa un número entero mayor o igual a 0.")
            return

        self.cargar_numero(n_dat)

    def cargar_numero(self, n_dat):
        self.var_n.set(str(n_dat))
        self.pan_x = 0.0
        self.pan_y = 0.0
        resultado_final_dat, self.pasos, self.nodos = generar_traza_s(n_dat)
        self.ancho_arbol, self.alto_arbol = calcular_layout_ordenado(self.nodos)
        self.lbl_resultado.config(text=f"Resultado S({n_dat}) = {resultado_final_dat}")

        for fila_dat in self.tree.get_children():
            self.tree.delete(fila_dat)

        for p_dat in self.pasos:
            self.tree.insert(
                "",
                "end",
                iid=str(p_dat["paso"]),
                values=(
                    p_dat["paso"],
                    p_dat["llamada"],
                    p_dat["menor_10"],
                    p_dat["div_10"],
                    p_dat["mod_10"],
                    p_dat["que_hace"],
                    p_dat["resultado"],
                ),
            )

        self.indice_paso = -1
        self._actualizar_vista()

    def _actualizar_vista(self):
        for nd_dat in self.nodos:
            nd_dat["estado"] = "pendiente"

        nodo_actual_id_dat = None
        for i_dat in range(self.indice_paso + 1):
            ev_dat = self.pasos[i_dat]
            nd_dat = self.nodos[ev_dat["nodo_id"]]
            nodo_actual_id_dat = nd_dat["id"]
            if ev_dat["tipo"] == "base":
                nd_dat["estado"] = "resuelto"
            elif nd_dat["estado"] != "resuelto":
                nd_dat["estado"] = "activo"

        total_pasos_dat = len(self.pasos)
        self.lbl_paso.config(text=f"Paso {self.indice_paso + 1} / {total_pasos_dat}")

        if 0 <= self.indice_paso < total_pasos_dat:
            ev_actual_dat = self.pasos[self.indice_paso]
            self.lbl_explicacion.config(text=f"Paso {ev_actual_dat['paso']}: {ev_actual_dat['explicacion']}")
            iid = str(ev_actual_dat["paso"])
            self.tree.selection_set(iid)
            self.tree.see(iid)
        else:
            self.lbl_explicacion.config(
                text="Usa 'Siguiente ▶' o '▶ Auto' para ver cómo se evalúa primero lo de adentro y luego lo de afuera."
            )
            self.tree.selection_remove(self.tree.selection())

        self._dibujar_diagrama(nodo_actual_id_dat)

    def _dibujar_caja(self, x_dat, y_dat, w_dat, h_dat, fill, outline, width):
        r_dat = max(4.0, 10.0 * self.zoom)
        x0_dat, y0_dat, x1_dat, y1_dat = x_dat - w_dat / 2, y_dat - h_dat / 2, x_dat + w_dat / 2, y_dat + h_dat / 2
        pts_dat = [
            x0_dat + r_dat, y0_dat, x1_dat - r_dat, y0_dat, x1_dat, y0_dat, x1_dat, y0_dat + r_dat,
            x1_dat, y1_dat - r_dat, x1_dat, y1_dat, x1_dat - r_dat, y1_dat, x0_dat + r_dat, y1_dat,
            x0_dat, y1_dat, x0_dat, y1_dat - r_dat, x0_dat, y0_dat + r_dat, x0_dat, y0_dat,
        ]
        self.canvas.create_polygon(pts_dat, smooth=True, fill=fill, outline=outline, width=width)

    def _dibujar_diagrama(self, id_enfocado_dat=None):
        self.canvas.delete("all")
        if not self.nodos:
            return

        if id_enfocado_dat is None and 0 <= self.indice_paso < len(self.pasos):
            id_enfocado_dat = self.pasos[self.indice_paso]["nodo_id"]

        z_dat = self.zoom
        cw_dat = max(1.0, float(self.canvas.winfo_width()))
        ch_dat = max(1.0, float(self.canvas.winfo_height()))
        ancho_esc_dat = self.ancho_arbol * z_dat
        alto_esc_dat = self.alto_arbol * z_dat

        base_x_dat = max(0.0, (cw_dat - ancho_esc_dat) / 2.0)
        ox_dat = base_x_dat + self.pan_x
        oy_dat = self.pan_y

        caja_w_dat, caja_h_dat = 92 * z_dat, 48 * z_dat
        f_titulo_dat = max(7, int(round(9 * z_dat)))
        f_sub_dat = max(6, int(round(8 * z_dat)))
        f_rama_dat = max(6, int(round(8 * z_dat)))

        # Líneas de conexión y etiquetas de rama
        for nd_dat in self.nodos:
            px_dat, py_dat = nd_dat["x"] * z_dat + ox_dat, nd_dat["y"] * z_dat + oy_dat
            for etiqueta_dat, h_id_dat in nd_dat["hijos"]:
                hijo_dat = self.nodos[h_id_dat]
                hx_dat, hy_dat = hijo_dat["x"] * z_dat + ox_dat, hijo_dat["y"] * z_dat + oy_dat
                activa_dat = hijo_dat["estado"] != "pendiente"
                _, b_hijo_dat = CTE_PALETA_NODOS.get(hijo_dat["rol"], ("#FDE8EF", "#C84B7E"))
                color_lin_dat = b_hijo_dat if activa_dat else "#E8C8D5"
                grosor_dat = max(1.0, (2.4 if activa_dat else 1.4) * z_dat)

                y_ini_dat = py_dat + caja_h_dat / 2
                y_fin_dat = hy_dat - caja_h_dat / 2
                self.canvas.create_line(px_dat, y_ini_dat, hx_dat, y_fin_dat, fill=color_lin_dat, width=grosor_dat)

                mx_dat = (px_dat + hx_dat) / 2.0
                my_dat = (y_ini_dat + y_fin_dat) / 2.0
                self.canvas.create_text(
                    mx_dat,
                    my_dat,
                    text=etiqueta_dat,
                    fill=self.accent_dark if activa_dat else "#B58BA0",
                    font=("Segoe UI", f_rama_dat, "bold"),
                )

        # Nodos
        for nd_dat in self.nodos:
            x_dat, y_dat = nd_dat["x"] * z_dat + ox_dat, nd_dat["y"] * z_dat + oy_dat
            fill_c_dat, outline_c_dat = CTE_PALETA_NODOS.get(nd_dat["rol"], ("#FDE8EF", "#C84B7E"))
            if nd_dat["estado"] == "pendiente":
                fill_c_dat = "#FFFDFE"
            grosor_dat = max(2.0, (3.5 if nd_dat["id"] == id_enfocado_dat else 2.0) * z_dat)

            self._dibujar_caja(x_dat, y_dat, caja_w_dat, caja_h_dat, fill_c_dat, outline_c_dat, grosor_dat)
            self.canvas.create_text(
                x_dat,
                y_dat - 9 * z_dat,
                text=f"S({nd_dat['n']})",
                fill=self.text_main,
                font=("Segoe UI", f_titulo_dat, "bold"),
            )
            estado_txt_dat = f"= {nd_dat['resultado']}" if nd_dat["estado"] != "pendiente" else f"paso {nd_dat['paso_aparicion']}"
            self.canvas.create_text(
                x_dat,
                y_dat + 10 * z_dat,
                text=estado_txt_dat,
                fill=self.accent_dark if nd_dat["estado"] != "pendiente" else self.text_muted,
                font=("Segoe UI", f_sub_dat, "bold"),
            )

        bbox_dat = self.canvas.bbox("all")
        if bbox_dat:
            x0_dat, y0_dat, x1_dat, y1_dat = bbox_dat
            pad_x_dat = max(80.0, cw_dat * 0.5)
            pad_y_dat = max(80.0, ch_dat * 0.5)
            self.canvas.configure(
                scrollregion=(
                    min(x0_dat - pad_x_dat, 0.0),
                    min(y0_dat - pad_y_dat, 0.0),
                    max(x1_dat + pad_x_dat, cw_dat),
                    max(y1_dat + pad_y_dat, ch_dat),
                )
            )

    def _drag_start(self, event_dat):
        self._drag_last = (event_dat.x, event_dat.y)
        self.canvas.configure(cursor="hand2")

    def _drag_move(self, event_dat):
        if self._drag_last is None:
            return
        self.pan_x += event_dat.x - self._drag_last[0]
        self.pan_y += event_dat.y - self._drag_last[1]
        self._drag_last = (event_dat.x, event_dat.y)
        self._dibujar_diagrama()

    def _drag_end(self, _event):
        self._drag_last = None
        self.canvas.configure(cursor="fleur")

    def _scroll_x(self, *args_dat):
        if args_dat[0] == "moveto":
            frac_dat = float(args_dat[1])
            cw_dat = max(1.0, float(self.canvas.winfo_width()))
            total_w_dat = max(cw_dat, self.ancho_arbol * self.zoom)
            self.pan_x = -frac_dat * max(0.0, total_w_dat - cw_dat)
            self._dibujar_diagrama()
        elif args_dat[0] == "scroll":
            self.pan_x -= float(args_dat[1]) * (90.0 if args_dat[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _scroll_y(self, *args_dat):
        if args_dat[0] == "moveto":
            frac_dat = float(args_dat[1])
            ch_dat = max(1.0, float(self.canvas.winfo_height()))
            total_h_dat = max(ch_dat, self.alto_arbol * self.zoom)
            self.pan_y = -frac_dat * max(0.0, total_h_dat - ch_dat)
            self._dibujar_diagrama()
        elif args_dat[0] == "scroll":
            self.pan_y -= float(args_dat[1]) * (90.0 if args_dat[2] == "units" else 260.0)
            self._dibujar_diagrama()

    def _on_mousewheel(self, event_dat):
        if event_dat.delta > 0:
            self._aplicar_zoom(1.12, event_dat.x, event_dat.y)
        elif event_dat.delta < 0:
            self._aplicar_zoom(1 / 1.12, event_dat.x, event_dat.y)

    def _aplicar_zoom(self, factor_dat, cx_dat, cy_dat):
        nuevo_dat = max(self.zoom_min, min(self.zoom_max, self.zoom * factor_dat))
        if abs(nuevo_dat - self.zoom) < 1e-4:
            return
        ratio_dat = nuevo_dat / self.zoom
        self.pan_x = cx_dat - (cx_dat - self.pan_x) * ratio_dat
        self.pan_y = cy_dat - (cy_dat - self.pan_y) * ratio_dat
        self.zoom = nuevo_dat
        self.btn_zoom.config(text=f"🔍 {int(round(self.zoom * 100))}%")
        self._dibujar_diagrama()

    def resetear_vista(self):
        self.zoom = 1.0
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.btn_zoom.config(text="🔍 100%")
        self._dibujar_diagrama()

    def paso_siguiente(self):
        if self.indice_paso < len(self.pasos) - 1:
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
            if self.indice_paso >= len(self.pasos) - 1:
                self.indice_paso = -1
            self.btn_auto.config(text="⏸ Pausar")
            self._ciclo_auto()

    def _ciclo_auto(self):
        if self.indice_paso < len(self.pasos) - 1:
            self.paso_siguiente()
            self.auto_job = self.root.after(700, self._ciclo_auto)
        else:
            self._detener_auto()

    def _detener_auto(self):
        if self.auto_job is not None:
            self.root.after_cancel(self.auto_job)
            self.auto_job = None
        self.btn_auto.config(text="▶ Auto")


if __name__ == "__main__":
    root_dat = tk.Tk()
    app_dat = AppRecursionAnidadaS(root_dat)
    root_dat.mainloop()
