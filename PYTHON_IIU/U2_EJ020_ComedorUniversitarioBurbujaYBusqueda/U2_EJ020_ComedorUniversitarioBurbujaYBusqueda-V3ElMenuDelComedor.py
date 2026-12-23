import tkinter as tk
from tkinter import ttk


def obtener_platos():
    raw_dat = [
        (1, "Aji de gallina", 8, 45),
        (2, "Chairo", 5, 60),
        (3, "Trucha frita", 12, 25),
        (4, "Lomo saltado", 10, 50),
        (5, "Sopa de quinua", 4, 70),
        (6, "Pollo broaster", 9, 40),
        (7, "Cuy chactado", 25, 8),
        (8, "Tallarin saltado", 7, 30),
    ]
    return [
        {
            "orden": o_dat,
            "nombre": n_dat,
            "precio": p_dat,
            "unidades": u_dat,
            "ingreso": p_dat * u_dat,
        }
        for o_dat, n_dat, p_dat, u_dat in raw_dat
    ]


def antes_en_ranking(a_dat, b_dat):
    if a_dat["ingreso"] != b_dat["ingreso"]:
        return a_dat["ingreso"] > b_dat["ingreso"]
    return a_dat["unidades"] > b_dat["unidades"]


def burbuja_bandera(lista_original_dat):
    arr_dat = [dict(x_dat) for x_dat in lista_original_dat]
    n_dat = len(arr_dat)
    comps_dat = 0
    inters_dat = 0
    pasadas_dat = 0

    for i_dat in range(n_dat - 1):
        pasadas_dat += 1
        cambio_dat = False
        for j_dat in range(n_dat - 1 - i_dat):
            comps_dat += 1
            if not antes_en_ranking(arr_dat[j_dat], arr_dat[j_dat + 1]):
                arr_dat[j_dat], arr_dat[j_dat + 1] = arr_dat[j_dat + 1], arr_dat[j_dat]
                inters_dat += 1
                cambio_dat = True
        if not cambio_dat:
            break

    return {
        "ordenado": arr_dat,
        "comparaciones": comps_dat,
        "intercambios": inters_dat,
        "pasadas": pasadas_dat,
    }


def buscar_nombre_secuencial(ranking_dat, nombre_dat):
    objetivo_dat = nombre_dat.strip().lower()
    for idx_dat, plato_dat in enumerate(ranking_dat):
        if plato_dat["nombre"].lower() == objetivo_dat:
            return idx_dat + 1, plato_dat
    return -1, None


def buscar_primer_menor_250(ranking_dat):
    for idx_dat, plato_dat in enumerate(ranking_dat):
        if plato_dat["ingreso"] < 250:
            return idx_dat + 1, plato_dat
    return -1, None


def resumen_general(platos_dat):
    total_ing_dat = sum(p_dat["ingreso"] for p_dat in platos_dat)
    prom_ing_dat = total_ing_dat / len(platos_dat)
    sobre_prom_dat = sum(1 for p_dat in platos_dat if p_dat["ingreso"] > prom_ing_dat)
    total_uni_dat = sum(p_dat["unidades"] for p_dat in platos_dat)
    mas_vendido_dat = max(platos_dat, key=lambda p_dat: p_dat["unidades"])
    return {
        "total_ingreso": total_ing_dat,
        "promedio": prom_ing_dat,
        "sobre_promedio": sobre_prom_dat,
        "total_unidades": total_uni_dat,
        "mas_vendido": mas_vendido_dat,
    }


class VentanaComedorFemenina:
    def __init__(self, root_dat):
        self.root = root_dat
        self.root.title("El Menu del Comedor Universitario")
        self.root.geometry("1120x740")
        self.root.minsize(960, 650)

        self.bg_main = "#FFF8FA"
        self.bg_card = "#FFFFFF"
        self.bg_soft = "#FDECEF"
        self.border_col = "#F7CFD8"
        self.text_dark = "#4A2C3A"
        self.text_muted = "#8D6A79"
        self.accent_rose = "#E76F9A"
        self.accent_rose_hover = "#D45684"
        self.accent_plum = "#9D6B9F"
        self.accent_peach = "#F4978E"

        self.root.configure(bg=self.bg_main)

        self.platos = obtener_platos()
        self.res_orig = burbuja_bandera(self.platos)
        self.ranking = self.res_orig["ordenado"]
        self.stats = resumen_general(self.platos)

        self.escenarios = {
            "Original": self.res_orig,
            "Ya ordenado": burbuja_bandera(self.ranking),
            "Invertido": burbuja_bandera(list(reversed(self.ranking))),
        }

        self.secciones = {}
        self.botones_nav = {}

        self._configurar_estilos()
        self._construir_interfaz()
        self._mostrar_seccion("ranking")

    def _configurar_estilos(self):
        style = ttk.Style(self.root)
        style.theme_use("clam")

        style.configure(
            "Rosa.Treeview",
            background=self.bg_card,
            foreground=self.text_dark,
            fieldbackground=self.bg_card,
            rowheight=30,
            font=("Segoe UI", 10),
            borderwidth=0,
        )
        style.configure(
            "Rosa.Treeview.Heading",
            background=self.bg_soft,
            foreground=self.text_dark,
            font=("Segoe UI", 10, "bold"),
            relief="flat",
        )
        style.map(
            "Rosa.Treeview",
            background=[("selected", "#FAD2DC")],
            foreground=[("selected", self.text_dark)],
        )

    def _crear_boton_estilizado(self, parent_dat, texto_dat, comando_dat, bg=None, fg="#FFFFFF", padx=14, pady=7, font_size=9):
        color_base_dat = bg if bg else self.accent_rose
        return tk.Button(
            parent_dat,
            text=texto_dat,
            command=comando_dat,
            bg=color_base_dat,
            fg=fg,
            activebackground=self.accent_rose_hover,
            activeforeground="#FFFFFF",
            font=("Segoe UI", font_size, "bold"),
            relief="flat",
            bd=0,
            padx=padx,
            pady=pady,
            cursor="hand2",
        )

    def _construir_interfaz(self):
        header_dat = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=14)
        header_dat.pack(fill="x")

        tk.Label(
            header_dat,
            text="El Menu del Comedor Universitario",
            font=("Segoe UI", 18, "bold"),
            fg=self.text_dark,
            bg=self.bg_main,
        ).pack(anchor="w")

        tk.Label(
            header_dat,
            text="Ranking con burbuja y bandera (ingreso descendente y desempate por unidades) - Busqueda secuencial",
            font=("Segoe UI", 10),
            fg=self.text_muted,
            bg=self.bg_main,
        ).pack(anchor="w", pady=(2, 0))

        self._construir_kpis()
        self._construir_barra_botones_nav()

        self.area_contenido = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=8)
        self.area_contenido.pack(fill="both", expand=True)

        self.secciones["ranking"] = self._crear_seccion_ranking(self.area_contenido)
        self.secciones["busqueda"] = self._crear_seccion_busqueda(self.area_contenido)
        self.secciones["escenarios"] = self._crear_seccion_escenarios(self.area_contenido)
        self.secciones["interpretacion"] = self._crear_seccion_interpretacion(self.area_contenido)

    def _construir_kpis(self):
        kpis_dat = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=4)
        kpis_dat.pack(fill="x")

        items_dat = [
            ("INGRESO TOTAL", f"S/ {self.stats['total_ingreso']}", "#D84A7E"),
            ("PROMEDIO", f"S/ {self.stats['promedio']:.2f}", "#8E5B94"),
            ("SOBRE PROMEDIO", f"{self.stats['sobre_promedio']} platos", "#C8647B"),
            ("UNIDADES TOTALES", f"{self.stats['total_unidades']} u.", "#D97757"),
            ("MAS VENDIDO", f"{self.stats['mas_vendido']['nombre']} ({self.stats['mas_vendido']['unidades']})", "#B5527C"),
        ]

        for idx_dat, (titulo_dat, valor_dat, col_dat) in enumerate(items_dat):
            card_dat = tk.Frame(
                kpis_dat,
                bg=self.bg_card,
                padx=14,
                pady=10,
                highlightbackground=self.border_col,
                highlightthickness=1,
            )
            card_dat.grid(row=0, column=idx_dat, padx=(0, 10 if idx_dat < len(items_dat) - 1 else 0), sticky="nsew")
            kpis_dat.columnconfigure(idx_dat, weight=1)

            tk.Label(card_dat, text=titulo_dat, font=("Segoe UI", 8, "bold"), fg=self.text_muted, bg=self.bg_card).pack(anchor="w")
            tk.Label(card_dat, text=valor_dat, font=("Segoe UI", 11, "bold"), fg=col_dat, bg=self.bg_card).pack(anchor="w", pady=(3, 0))

    def _construir_barra_botones_nav(self):
        barra_dat = tk.Frame(self.root, bg=self.bg_main, padx=22, pady=6)
        barra_dat.pack(fill="x", pady=(6, 2))

        menu_items_dat = [
            ("ranking", "1-3. Ranking y Barras"),
            ("busqueda", "4. Busqueda Secuencial"),
            ("escenarios", "5. Escenarios y Metricas"),
            ("interpretacion", "6. Interpretacion"),
        ]

        for clave_dat, etiqueta_dat in menu_items_dat:
            btn_dat = self._crear_boton_estilizado(
                barra_dat,
                etiqueta_dat,
                lambda k_dat=clave_dat: self._mostrar_seccion(k_dat),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=16,
                pady=8,
                font_size=10,
            )
            btn_dat.pack(side="left", padx=(0, 8))
            self.botones_nav[clave_dat] = btn_dat

    def _mostrar_seccion(self, clave_activa_dat):
        for clave_dat, frame_dat in self.secciones.items():
            frame_dat.pack_forget()
            btn_dat = self.botones_nav[clave_dat]
            if clave_dat == clave_activa_dat:
                btn_dat.config(bg=self.accent_rose, fg="#FFFFFF")
            else:
                btn_dat.config(bg=self.bg_soft, fg=self.text_dark)
        self.secciones[clave_activa_dat].pack(fill="both", expand=True)

    def _crear_seccion_ranking(self, parent_dat):
        frame_dat = tk.Frame(parent_dat, bg=self.bg_main)

        izq_dat = tk.Frame(
            frame_dat,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        izq_dat.pack(side="left", fill="both", expand=True, padx=(0, 8))

        der_dat = tk.Frame(
            frame_dat,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        der_dat.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(
            izq_dat,
            text="Ranking Ordenado de Platos",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        cols_dat = ("puesto", "plato", "precio", "unidades", "ingreso")
        tree_dat = ttk.Treeview(izq_dat, columns=cols_dat, show="headings", height=9, style="Rosa.Treeview")
        for c_dat, txt_dat, w_dat in [
            ("puesto", "#", 45),
            ("plato", "Plato", 155),
            ("precio", "Precio", 65),
            ("unidades", "Unid.", 65),
            ("ingreso", "Ingreso", 80),
        ]:
            tree_dat.heading(c_dat, text=txt_dat)
            tree_dat.column(c_dat, width=w_dat, anchor="center" if c_dat != "plato" else "w")

        for idx_dat, p_dat in enumerate(self.ranking):
            tree_dat.insert(
                "",
                "end",
                values=(idx_dat + 1, p_dat["nombre"], f"S/ {p_dat['precio']}", p_dat["unidades"], f"S/ {p_dat['ingreso']}"),
            )
        tree_dat.pack(fill="both", expand=True)

        tk.Label(
            der_dat,
            text="Barras de Ingreso por Plato (S/)",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        tk.Label(
            der_dat,
            text=f"Linea punteada: Promedio semanal (S/ {self.stats['promedio']:.2f})",
            font=("Segoe UI", 9),
            fg=self.text_muted,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        canvas_dat = tk.Canvas(der_dat, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        canvas_dat.pack(fill="both", expand=True)

        paleta_dat = ["#F48FB1", "#CE93D8", "#F48FB1", "#FFAB91", "#F48FB1", "#CE93D8", "#FFAB91", "#F48FB1"]
        max_ing_dat = max(p_dat["ingreso"] for p_dat in self.ranking)
        prom_dat = self.stats["promedio"]

        def dibujar_barras(event_dat=None):
            canvas_dat.delete("all")
            w_dat = canvas_dat.winfo_width()
            h_dat = canvas_dat.winfo_height()
            if w_dat < 120 or h_dat < 120:
                return

            izq_m_dat = 130
            der_m_dat = 62
            sup_m_dat = 14
            inf_m_dat = 26
            area_w_dat = max(40, w_dat - izq_m_dat - der_m_dat)
            area_h_dat = max(40, h_dat - sup_m_dat - inf_m_dat)
            paso_dat = area_h_dat / len(self.ranking)
            alto_b_dat = max(12, paso_dat * 0.62)

            for i_dat, p_dat in enumerate(self.ranking):
                yc_dat = sup_m_dat + paso_dat * i_dat + paso_dat / 2
                largo_dat = (p_dat["ingreso"] / max_ing_dat) * area_w_dat
                canvas_dat.create_text(
                    izq_m_dat - 8,
                    yc_dat,
                    text=f"{i_dat + 1}. {p_dat['nombre']}",
                    anchor="e",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold" if p_dat["ingreso"] > prom_dat else "normal"),
                )
                canvas_dat.create_rectangle(izq_m_dat, yc_dat - alto_b_dat / 2, izq_m_dat + area_w_dat, yc_dat + alto_b_dat / 2, fill="#FCE4EC", outline="")
                canvas_dat.create_rectangle(izq_m_dat, yc_dat - alto_b_dat / 2, izq_m_dat + largo_dat, yc_dat + alto_b_dat / 2, fill=paleta_dat[i_dat % len(paleta_dat)], outline="")
                canvas_dat.create_text(
                    izq_m_dat + largo_dat + 7,
                    yc_dat,
                    text=f"S/ {p_dat['ingreso']}",
                    anchor="w",
                    fill=self.text_dark,
                    font=("Segoe UI", 9, "bold"),
                )

            x_prom_dat = izq_m_dat + (prom_dat / max_ing_dat) * area_w_dat
            canvas_dat.create_line(x_prom_dat, sup_m_dat - 4, x_prom_dat, h_dat - inf_m_dat + 4, fill=self.accent_plum, dash=(5, 3), width=2)
            canvas_dat.create_text(
                x_prom_dat,
                h_dat - inf_m_dat + 14,
                text=f"Prom S/ {prom_dat:.1f}",
                fill=self.accent_plum,
                font=("Segoe UI", 8, "bold"),
            )

        canvas_dat.bind("<Configure>", dibujar_barras)
        return frame_dat

    def _crear_seccion_busqueda(self, parent_dat):
        frame_dat = tk.Frame(parent_dat, bg=self.bg_main)

        card1_dat = tk.Frame(
            frame_dat,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        card1_dat.pack(fill="x", pady=(0, 12))

        tk.Label(
            card1_dat,
            text="4(a). Busqueda secuencial por nombre en el ranking",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        fila_dat = tk.Frame(card1_dat, bg=self.bg_card)
        fila_dat.pack(fill="x", pady=10)

        entrada_dat = tk.Entry(
            fila_dat,
            font=("Segoe UI", 10),
            bg="#FFFBFD",
            fg=self.text_dark,
            insertbackground=self.accent_rose,
            highlightbackground=self.border_col,
            highlightthickness=1,
            relief="flat",
            width=28,
        )
        entrada_dat.insert(0, "Trucha frita")
        entrada_dat.pack(side="left", padx=(0, 10), ipady=5)

        res_lbl_dat = tk.Label(card1_dat, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        res_lbl_dat.pack(anchor="w")

        def ejecutar_busqueda(texto_dat=None):
            nombre_dat = texto_dat if texto_dat is not None else entrada_dat.get()
            entrada_dat.delete(0, "end")
            entrada_dat.insert(0, nombre_dat)
            puesto_dat, plato_dat = buscar_nombre_secuencial(self.ranking, nombre_dat)
            if plato_dat:
                res_lbl_dat.config(
                    text=f"Encontrado: '{plato_dat['nombre']}' esta en el puesto #{puesto_dat} (Ingreso: S/ {plato_dat['ingreso']}, {plato_dat['unidades']} u.)",
                    fg="#B83B6F",
                )
            else:
                res_lbl_dat.config(
                    text=f"'{nombre_dat.strip()}' no figura en el ranking (resultado: -1).",
                    fg=self.accent_plum,
                )

        self._crear_boton_estilizado(fila_dat, "Buscar", lambda: ejecutar_busqueda(), bg=self.accent_rose).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(fila_dat, "Existe: Trucha frita", lambda: ejecutar_busqueda("Trucha frita"), bg=self.accent_plum).pack(side="left", padx=(0, 6))
        self._crear_boton_estilizado(fila_dat, "No existe: Arroz con pollo", lambda: ejecutar_busqueda("Arroz con pollo"), bg=self.accent_peach).pack(side="left")

        ejecutar_busqueda("Trucha frita")

        card2_dat = tk.Frame(
            frame_dat,
            bg=self.bg_card,
            padx=20,
            pady=18,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        card2_dat.pack(fill="x")

        tk.Label(
            card2_dat,
            text="4(b). Primer plato del ranking con ingreso menor a S/ 250",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w")

        p_250_dat, pl_250_dat = buscar_primer_menor_250(self.ranking)
        if pl_250_dat:
            txt_250_dat = f"Puesto #{p_250_dat}: {pl_250_dat['nombre']} con ingreso S/ {pl_250_dat['ingreso']} ({pl_250_dat['unidades']} unidades)"
        else:
            txt_250_dat = "Ningun plato tiene ingreso menor a S/ 250."

        tk.Label(card2_dat, text=txt_250_dat, font=("Segoe UI", 10, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(8, 0))

        return frame_dat

    def _crear_seccion_escenarios(self, parent_dat):
        frame_dat = tk.Frame(parent_dat, bg=self.bg_main)

        panel_btns_dat = tk.Frame(
            frame_dat,
            bg=self.bg_card,
            padx=18,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        panel_btns_dat.pack(fill="x", pady=(0, 10))

        tk.Label(
            panel_btns_dat,
            text="5. Elige un escenario para ver el trabajo de Burbuja con Bandera",
            font=("Segoe UI", 12, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 8))

        fila_btns_dat = tk.Frame(panel_btns_dat, bg=self.bg_card)
        fila_btns_dat.pack(anchor="w")

        lbl_metricas_dat = tk.Label(panel_btns_dat, text="", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card)
        lbl_metricas_dat.pack(anchor="w", pady=(10, 0))

        cuerpo_dat = tk.Frame(frame_dat, bg=self.bg_main)
        cuerpo_dat.pack(fill="both", expand=True)

        caja_barras_dat = tk.Frame(
            cuerpo_dat,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        caja_barras_dat.pack(side="left", fill="both", expand=True, padx=(0, 8))

        caja_lista_dat = tk.Frame(
            cuerpo_dat,
            bg=self.bg_card,
            padx=14,
            pady=14,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        caja_lista_dat.pack(side="right", fill="both", expand=True, padx=(8, 0))

        tk.Label(caja_barras_dat, text="Barras de Pasadas, Comparaciones e Intercambios", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        canvas_m_dat = tk.Canvas(caja_barras_dat, bg="#FFFBFD", highlightthickness=1, highlightbackground=self.border_col)
        canvas_m_dat.pack(fill="both", expand=True)

        tk.Label(caja_lista_dat, text="Orden Resultante del Escenario", font=("Segoe UI", 11, "bold"), fg=self.text_dark, bg=self.bg_card).pack(anchor="w", pady=(0, 6))
        listbox_dat = tk.Listbox(
            caja_lista_dat,
            bg="#FFFBFD",
            fg=self.text_dark,
            selectbackground="#FAD2DC",
            selectforeground=self.text_dark,
            font=("Segoe UI", 10),
            relief="flat",
            highlightthickness=1,
            highlightbackground=self.border_col,
        )
        listbox_dat.pack(fill="both", expand=True)

        botones_esc_dat = {}

        def dibujar_metricas(event_dat=None):
            canvas_m_dat.delete("all")
            w_dat = canvas_m_dat.winfo_width()
            h_dat = canvas_m_dat.winfo_height()
            if w_dat < 120 or h_dat < 120:
                return

            m_izq_dat, m_der_dat, m_sup_dat, m_inf_dat = 135, 50, 14, 18
            aw_dat = max(40, w_dat - m_izq_dat - m_der_dat)
            ah_dat = max(40, h_dat - m_sup_dat - m_inf_dat)

            filas_dat = []
            for nom_dat, d_dat in self.escenarios.items():
                filas_dat.append((f"{nom_dat} - Pasadas", d_dat["pasadas"], "#F48FB1"))
                filas_dat.append((f"{nom_dat} - Comps", d_dat["comparaciones"], "#CE93D8"))
                filas_dat.append((f"{nom_dat} - Interc", d_dat["intercambios"], "#FFAB91"))

            max_v_dat = max(v_dat for _, v_dat, _ in filas_dat) or 1
            paso_dat = ah_dat / len(filas_dat)
            alto_dat = max(10, paso_dat * 0.62)

            for i_dat, (etq_dat, val_dat, col_dat) in enumerate(filas_dat):
                yc_dat = m_sup_dat + paso_dat * i_dat + paso_dat / 2
                largo_dat = (val_dat / max_v_dat) * aw_dat
                canvas_m_dat.create_text(m_izq_dat - 8, yc_dat, text=etq_dat, anchor="e", fill=self.text_dark, font=("Segoe UI", 8, "bold"))
                canvas_m_dat.create_rectangle(m_izq_dat, yc_dat - alto_dat / 2, m_izq_dat + aw_dat, yc_dat + alto_dat / 2, fill="#FCE4EC", outline="")
                canvas_m_dat.create_rectangle(m_izq_dat, yc_dat - alto_dat / 2, m_izq_dat + largo_dat, yc_dat + alto_dat / 2, fill=col_dat, outline="")
                canvas_m_dat.create_text(m_izq_dat + largo_dat + 6, yc_dat, text=str(val_dat), anchor="w", fill=self.text_dark, font=("Segoe UI", 8, "bold"))

        def seleccionar_escenario(nombre_esc_dat):
            for k_dat, b_dat in botones_esc_dat.items():
                if k_dat == nombre_esc_dat:
                    b_dat.config(bg=self.accent_rose, fg="#FFFFFF")
                else:
                    b_dat.config(bg=self.bg_soft, fg=self.text_dark)

            d_dat = self.escenarios[nombre_esc_dat]
            lbl_metricas_dat.config(
                text=f"{nombre_esc_dat}  ->  Pasadas: {d_dat['pasadas']}   |   Comparaciones: {d_dat['comparaciones']}   |   Intercambios: {d_dat['intercambios']}"
            )
            listbox_dat.delete(0, "end")
            for idx_dat, p_dat in enumerate(d_dat["ordenado"]):
                listbox_dat.insert("end", f"  #{idx_dat + 1}   {p_dat['nombre']}   -   S/ {p_dat['ingreso']}   ({p_dat['unidades']} u.)")
            dibujar_metricas()

        for nombre_esc_dat in self.escenarios:
            b_dat = self._crear_boton_estilizado(
                fila_btns_dat,
                nombre_esc_dat,
                lambda n_dat=nombre_esc_dat: seleccionar_escenario(n_dat),
                bg=self.bg_soft,
                fg=self.text_dark,
                padx=14,
                pady=6,
            )
            b_dat.pack(side="left", padx=(0, 8))
            botones_esc_dat[nombre_esc_dat] = b_dat

        canvas_m_dat.bind("<Configure>", dibujar_metricas)
        seleccionar_escenario("Original")

        return frame_dat

    def _crear_seccion_interpretacion(self, parent_dat):
        frame_dat = tk.Frame(parent_dat, bg=self.bg_main)

        card_dat = tk.Frame(
            frame_dat,
            bg=self.bg_card,
            padx=22,
            pady=20,
            highlightbackground=self.border_col,
            highlightthickness=1,
        )
        card_dat.pack(fill="both", expand=True)

        tk.Label(
            card_dat,
            text="6. Interpretacion de Resultados",
            font=("Segoe UI", 13, "bold"),
            fg=self.text_dark,
            bg=self.bg_card,
        ).pack(anchor="w", pady=(0, 12))

        puntos_dat = [
            (
                "Rentabilidad vs. unidades vendidas:",
                "Sopa de quinua es el plato mas vendido (70 unidades), pero genera S/ 280. En cambio, Lomo saltado lidera en ingresos con S/ 500 (50 unidades), confirmando que vender mas unidades no siempre deja mas dinero.",
            ),
            (
                "Desempate en el ranking:",
                "En empates de ingreso (Aji de gallina y Pollo broaster con S/ 360; Chairo y Trucha frita con S/ 300), se ubica primero el plato con mayor cantidad de unidades vendidas.",
            ),
            (
                "Promedio y primer plato bajo S/ 250:",
                f"El ingreso total es S/ {self.stats['total_ingreso']} y el promedio por plato es S/ {self.stats['promedio']:.2f} ({self.stats['sobre_promedio']} platos lo superan). El primer plato del ranking con ingreso menor a S/ 250 es Tallarin saltado (S/ 210).",
            ),
            (
                "Trabajo del algoritmo con bandera:",
                "Si la lista ya viene ordenada, la bandera detiene el algoritmo en 1 sola pasada sin intercambios; si viene invertida, realiza el maximo de pasadas, comparaciones e intercambios.",
            ),
        ]

        for titulo_dat, desc_dat in puntos_dat:
            tk.Label(card_dat, text=f"- {titulo_dat}", font=("Segoe UI", 10, "bold"), fg=self.accent_rose, bg=self.bg_card).pack(anchor="w", pady=(6, 2))
            tk.Label(card_dat, text=desc_dat, font=("Segoe UI", 10), fg=self.text_dark, bg=self.bg_card, wraplength=980, justify="left").pack(anchor="w", padx=(14, 4))

        return frame_dat


if __name__ == "__main__":
    root_dat = tk.Tk()
    app_dat = VentanaComedorFemenina(root_dat)
    root_dat.mainloop()
