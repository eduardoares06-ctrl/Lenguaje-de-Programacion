import tkinter as tk
from tkinter import messagebox
import random

# --- PALETA PASTEL & AESTHETIC ---
CTE_BG_MAIN = "#F5F3FF"        # Lavanda ultra claro (Fondo principal)
CTE_BG_CARD = "#FFFFFF"        # Blanco puro (Tarjetas)
CTE_BG_SOFT_BLUE = "#E0F2FE"   # Azul cielo pastel (Inputs y detalles)
CTE_BG_SOFT_PURPLE = "#EDE9FE" # Lila suave (Celdas)

CTE_PURPLE_PRIMARY = "#7C3AED" # Morado elegante
CTE_PURPLE_PASTEL = "#A78BFA"  # Lila pastel (Botones)
CTE_BLUE_PASTEL = "#38BDF8"    # Azul celeste vibrante
CTE_PINK_PASTEL = "#F472B6"    # Rosa suave para acentos
CTE_MINT_SUCCESS = "#10B981"   # Verde esmeralda pastel (Encontrado)
CTE_YELLOW_SCAN = "#FBBF24"    # Ámbar suave (Evaluando)
CTE_CORAL_ERROR = "#F43F5E"    # Coral (No encontrado)

CTE_TEXT_DARK = "#1E1B4B"      # Azul/Morado oscuro muy legible
CTE_TEXT_MUTED = "#6B7280"     # Gris suave para subtítulos

class BotonPastel(tk.Canvas):
    """Botón personalizado con esquinas redondeadas estilo píldora."""
    def __init__(self, parent_dat, text, bg_color_dat, hover_color_dat, command, width=130, height=36, fg_color_dat="#FFFFFF"):
        super().__init__(parent_dat, width=width, height=height, bg=parent_dat["bg"], highlightthickness=0, cursor="hand2")
        self.command = command
        self.bg_color = bg_color_dat
        self.hover_color = hover_color_dat
        self.fg_color = fg_color_dat
        self.text = text
        self.w = width
        self.h = height

        self.rect = self._dibujar_pildora(2, 2, width-2, height-2, radius=16, fill=bg_color_dat)
        self.txt = self.create_text(width/2, height/2, text=text, fill=fg_color_dat, font=("Segoe UI", 9, "bold"))

        self.bind("<Enter>", self._on_enter)
        self.bind("<Leave>", self._on_leave)
        self.bind("<Button-1>", self._on_click)

    def _dibujar_pildora(self, x1_dat, y1_dat, x2_dat, y2_dat, radius=18, **kwargs_dat):
        points_dat = [
            x1_dat+radius, y1_dat, x1_dat+radius, y1_dat, x2_dat-radius, y1_dat, x2_dat-radius, y1_dat,
            x2_dat, y1_dat, x2_dat, y1_dat+radius, x2_dat, y1_dat+radius, x2_dat, y2_dat-radius,
            x2_dat, y2_dat-radius, x2_dat, y2_dat, x2_dat-radius, y2_dat, x2_dat-radius, y2_dat,
            x1_dat+radius, y2_dat, x1_dat+radius, y2_dat, x1_dat, y2_dat, x1_dat, y2_dat-radius,
            x1_dat, y2_dat-radius, x1_dat, y1_dat+radius, x1_dat, y1_dat+radius, x1_dat, y1_dat
        ]
        return self.create_polygon(points_dat, smooth=True, **kwargs_dat)

    def _on_enter(self, e_dat):
        self.itemconfig(self.rect, fill=self.hover_color)

    def _on_leave(self, e_dat):
        self.itemconfig(self.rect, fill=self.bg_color)

    def _on_click(self, e_dat):
        if self.command:
            self.command()


class BuscadorPastelApp:
    def __init__(self, root_dat):
        self.root = root_dat
        self.root.title("✨ Buscador Secuencial — Estilo Pastel ✨")
        self.root.geometry("940x760")
        self.root.configure(bg=CTE_BG_MAIN)
        self.root.resizable(False, False)

        self.arreglo = []
        self.cajas_elementos = []
        self.historial_busquedas = []
        self.buscando = False

        self._construir_interfaz()

    def _construir_interfaz(self):
        # --- ENCABEZADO ---
        header_dat = tk.Frame(self.root, bg=CTE_BG_MAIN)
        header_dat.pack(fill="x", pady=(15, 5), padx=30)

        tk.Label(
            header_dat, text="Visualizador de Búsqueda Lineal", 
            font=("Segoe UI", 18, "bold"), bg=CTE_BG_MAIN, fg=CTE_TEXT_DARK
        ).pack(side="left")

        # Asistente virtual de estado (sin nombres explícitos)
        self.lbl_estado_sistema = tk.Label(
            header_dat, text="● Sistema listo para operar", 
            font=("Segoe UI", 10, "bold"), bg=CTE_BG_CARD, fg=CTE_PURPLE_PRIMARY,
            padx=12, pady=5, highlightbackground=CTE_PURPLE_PASTEL, highlightthickness=1
        )
        self.lbl_estado_sistema.pack(side="right")

        # --- PANEL 1: GESTIÓN DE DATOS Y ESTADÍSTICAS ---
        panel_datos_dat = tk.Frame(self.root, bg=CTE_BG_CARD, highlightbackground=CTE_PURPLE_PASTEL, highlightthickness=1)
        panel_datos_dat.pack(fill="x", padx=30, pady=6)

        tk.Label(
            panel_datos_dat, text="1. Configuración del Arreglo (Clic en cualquier celda para eliminarla individualmente)", 
            font=("Segoe UI", 9, "bold"), bg=CTE_BG_CARD, fg=CTE_TEXT_MUTED
        ).grid(row=0, column=0, columnspan=6, sticky="w", padx=15, pady=(8, 2))

        tk.Label(panel_datos_dat, text="Valor:", font=("Segoe UI", 9, "bold"), bg=CTE_BG_CARD, fg=CTE_TEXT_DARK).grid(row=1, column=0, padx=(15, 4), pady=8)

        self.entry_elemento = tk.Entry(
            panel_datos_dat, font=("Segoe UI", 10, "bold"), width=7, justify="center",
            bg=CTE_BG_SOFT_BLUE, fg=CTE_TEXT_DARK, insertbackground=CTE_PURPLE_PRIMARY,
            relief="flat", highlightbackground=CTE_BLUE_PASTEL, highlightthickness=1
        )
        self.entry_elemento.grid(row=1, column=1, padx=4, pady=8, ipady=3)
        self.entry_elemento.bind("<Return>", lambda e_dat: self.agregar_elemento())

        BotonPastel(panel_datos_dat, "+ Agregar", CTE_PURPLE_PASTEL, "#8B5CF6", self.agregar_elemento, width=110).grid(row=1, column=2, padx=4)
        BotonPastel(panel_datos_dat, "🎲 Aleatorio", CTE_BLUE_PASTEL, "#0284C7", self.generar_aleatorio, width=110).grid(row=1, column=3, padx=4)
        BotonPastel(panel_datos_dat, "📊 Ordenar", "#6366F1", "#4F46E5", self.ordenar_arreglo, width=110).grid(row=1, column=4, padx=4)
        BotonPastel(panel_datos_dat, "🗑️ Limpiar", CTE_PINK_PASTEL, "#EC4899", self.limpiar_arreglo, width=110).grid(row=1, column=5, padx=(4, 15))

        # Sub-panel de Estadísticas instantáneas (NUEVA FUNCIÓN 1)
        stats_frame_dat = tk.Frame(panel_datos_dat, bg=CTE_BG_SOFT_PURPLE, padx=10, pady=4)
        stats_frame_dat.grid(row=2, column=0, columnspan=6, sticky="ew", padx=15, pady=(0, 8))
        
        self.lbl_stat_count = tk.Label(stats_frame_dat, text="Elementos: 0", font=("Segoe UI", 8, "bold"), bg=CTE_BG_SOFT_PURPLE, fg=CTE_TEXT_DARK)
        self.lbl_stat_count.pack(side="left", padx=10)
        self.lbl_stat_min = tk.Label(stats_frame_dat, text="Mínimo: -", font=("Segoe UI", 8, "bold"), bg=CTE_BG_SOFT_PURPLE, fg=CTE_TEXT_DARK)
        self.lbl_stat_min.pack(side="left", padx=10)
        self.lbl_stat_max = tk.Label(stats_frame_dat, text="Máximo: -", font=("Segoe UI", 8, "bold"), bg=CTE_BG_SOFT_PURPLE, fg=CTE_TEXT_DARK)
        self.lbl_stat_max.pack(side="left", padx=10)
        self.lbl_stat_prom = tk.Label(stats_frame_dat, text="Promedio: -", font=("Segoe UI", 8, "bold"), bg=CTE_BG_SOFT_PURPLE, fg=CTE_TEXT_DARK)
        self.lbl_stat_prom.pack(side="left", padx=10)

        # --- PANEL 2: VISUALIZACIÓN DEL ARREGLO ---
        panel_visual_dat = tk.Frame(self.root, bg=CTE_BG_CARD, highlightbackground=CTE_BLUE_PASTEL, highlightthickness=1)
        panel_visual_dat.pack(fill="x", padx=30, pady=6)

        tk.Label(
            panel_visual_dat, text="2. Memoria Activa", 
            font=("Segoe UI", 9, "bold"), bg=CTE_BG_CARD, fg=CTE_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(8, 2))

        self.frame_arreglo = tk.Frame(panel_visual_dat, bg=CTE_BG_CARD, height=105)
        self.frame_arreglo.pack(fill="x", padx=15, pady=8)
        self.frame_arreglo.pack_propagate(False)

        self._mostrar_placeholder_vacio()

        # --- PANEL 3: CONTROLES DE BÚSQUEDA ---
        panel_busqueda_dat = tk.Frame(self.root, bg=CTE_BG_CARD, highlightbackground=CTE_PURPLE_PASTEL, highlightthickness=1)
        panel_busqueda_dat.pack(fill="x", padx=30, pady=6)

        tk.Label(
            panel_busqueda_dat, text="3. Ejecución de Búsqueda Secuencial", 
            font=("Segoe UI", 9, "bold"), bg=CTE_BG_CARD, fg=CTE_TEXT_MUTED
        ).grid(row=0, column=0, columnspan=5, sticky="w", padx=15, pady=(8, 2))

        tk.Label(panel_busqueda_dat, text="Valor a buscar:", font=("Segoe UI", 9, "bold"), bg=CTE_BG_CARD, fg=CTE_TEXT_DARK).grid(row=1, column=0, padx=(15, 4), pady=10)

        self.entry_buscar = tk.Entry(
            panel_busqueda_dat, font=("Segoe UI", 10, "bold"), width=7, justify="center",
            bg=CTE_BG_SOFT_BLUE, fg=CTE_TEXT_DARK, insertbackground=CTE_PURPLE_PRIMARY,
            relief="flat", highlightbackground=CTE_BLUE_PASTEL, highlightthickness=1
        )
        self.entry_buscar.grid(row=1, column=1, padx=4, pady=10, ipady=3)
        self.entry_buscar.bind("<Return>", lambda e_dat: self.iniciar_busqueda())

        BotonPastel(panel_busqueda_dat, "🚀 Iniciar Búsqueda", CTE_PURPLE_PRIMARY, "#6D28D9", self.iniciar_busqueda, width=150).grid(row=1, column=2, padx=10)

        tk.Label(panel_busqueda_dat, text="Velocidad (ms):", font=("Segoe UI", 8, "bold"), bg=CTE_BG_CARD, fg=CTE_TEXT_MUTED).grid(row=1, column=3, padx=(15, 4))
        
        self.velocidad = tk.Scale(
            panel_busqueda_dat, from_=800, to=100, orient="horizontal", showvalue=False,
            bg=CTE_BG_CARD, troughcolor=CTE_BG_SOFT_PURPLE, activebackground=CTE_PINK_PASTEL,
            highlightthickness=0, length=120
        )
        self.velocidad.set(400)
        self.velocidad.grid(row=1, column=4, padx=4)

        # --- PANEL 4: RESULTADOS Y MÉTRICAS (Similares a tu C++) ---
        panel_resultados_dat = tk.Frame(self.root, bg=CTE_BG_CARD, highlightbackground=CTE_PINK_PASTEL, highlightthickness=1)
        panel_resultados_dat.pack(fill="x", padx=30, pady=6)

        tk.Label(
            panel_resultados_dat, text="4. Reporte y Métricas de Ejecución", 
            font=("Segoe UI", 9, "bold"), bg=CTE_BG_CARD, fg=CTE_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(8, 4))

        metrics_frame_dat = tk.Frame(panel_resultados_dat, bg=CTE_BG_CARD)
        metrics_frame_dat.pack(fill="x", padx=12, pady=(0, 8))

        self.lbl_estado = self._crear_tarjeta_metrica(metrics_frame_dat, "ESTADO", "En espera", CTE_TEXT_MUTED, CTE_BG_SOFT_PURPLE)
        self.lbl_indice = self._crear_tarjeta_metrica(metrics_frame_dat, "ÍNDICE (i)", "-", CTE_PURPLE_PRIMARY, CTE_BG_SOFT_BLUE)
        self.lbl_iteracion = self._crear_tarjeta_metrica(metrics_frame_dat, "ITERACIÓN", "0", "#0284C7", CTE_BG_SOFT_PURPLE)
        self.lbl_contenido = self._crear_tarjeta_metrica(metrics_frame_dat, "CONTENIDO", "-", "#DB2777", CTE_BG_SOFT_BLUE)

        # --- PANEL 5: HISTORIAL DE BÚSQUEDAS (NUEVA FUNCIÓN 2) ---
        panel_historial_dat = tk.Frame(self.root, bg=CTE_BG_CARD, highlightbackground=CTE_BLUE_PASTEL, highlightthickness=1)
        panel_historial_dat.pack(fill="both", expand=True, padx=30, pady=(6, 15))

        tk.Label(
            panel_historial_dat, text="5. Historial de Búsquedas Recientes", 
            font=("Segoe UI", 9, "bold"), bg=CTE_BG_CARD, fg=CTE_TEXT_MUTED
        ).pack(anchor="w", padx=15, pady=(6, 2))

        # Listbox con scroll para ver el historial
        hist_container_dat = tk.Frame(panel_historial_dat, bg=CTE_BG_CARD)
        hist_container_dat.pack(fill="both", expand=True, padx=15, pady=(0, 10))

        self.listbox_historial = tk.Listbox(
            hist_container_dat, font=("Consolas", 9), bg=CTE_BG_MAIN, fg=CTE_TEXT_DARK,
            relief="flat", highlightthickness=1, highlightbackground=CTE_BG_SOFT_PURPLE, height=4
        )
        self.listbox_historial.pack(side="left", fill="both", expand=True)

        scrollbar_dat = tk.Scrollbar(hist_container_dat, orient="vertical", command=self.listbox_historial.yview)
        scrollbar_dat.pack(side="right", fill="y")
        self.listbox_historial.config(yscrollcommand=scrollbar_dat.set)

    def _crear_tarjeta_metrica(self, parent_dat, titulo_dat, valor_inicial_dat, color_valor_dat, bg_tarjeta_dat):
        card_dat = tk.Frame(parent_dat, bg=bg_tarjeta_dat, padx=10, pady=8, highlightbackground="#E2E8F0", highlightthickness=1)
        card_dat.pack(side="left", expand=True, fill="both", padx=4)
        
        tk.Label(card_dat, text=titulo_dat, font=("Segoe UI", 8, "bold"), bg=bg_tarjeta_dat, fg=CTE_TEXT_MUTED).pack()
        lbl_val_dat = tk.Label(card_dat, text=valor_inicial_dat, font=("Consolas", 11, "bold"), bg=bg_tarjeta_dat, fg=color_valor_dat)
        lbl_val_dat.pack(pady=(3, 0))
        return lbl_val_dat

    def _mostrar_placeholder_vacio(self):
        tk.Label(
            self.frame_arreglo, text="[ El arreglo está vacío. Agrega valores o genera un conjunto aleatorio ]", 
            font=("Consolas", 9), bg=CTE_BG_CARD, fg=CTE_TEXT_MUTED
        ).pack(expand=True)

    def actualizar_estadisticas(self):
        if not self.arreglo:
            self.lbl_stat_count.config(text="Elementos: 0")
            self.lbl_stat_min.config(text="Mínimo: -")
            self.lbl_stat_max.config(text="Máximo: -")
            self.lbl_stat_prom.config(text="Promedio: -")
        else:
            n_dat = len(self.arreglo)
            self.lbl_stat_count.config(text=f"Elementos: {n_dat}")
            self.lbl_stat_min.config(text=f"Mínimo: {min(self.arreglo)}")
            self.lbl_stat_max.config(text=f"Máximo: {max(self.arreglo)}")
            self.lbl_stat_prom.config(text=f"Promedio: {sum(self.arreglo)/n_dat:.1f}")

    # --- LÓGICA DEL ARREGLO ---
    def agregar_elemento(self):
        if self.buscando: return
        val_str_dat = self.entry_elemento.get().strip()
        if not val_str_dat: return
        try:
            val_dat = int(val_str_dat)
            if len(self.arreglo) >= 15:
                messagebox.showwarning("Límite sugerido", "Se recomiendan máximo 15 elementos para una visualización fluida.")
                return
            self.arreglo.append(val_dat)
            self.entry_elemento.delete(0, tk.END)
            self.dibujar_arreglo()
            self.actualizar_estadisticas()
            self.resetear_metricas()
        except ValueError:
            messagebox.showerror("Error de formato", "Ingrese un número entero válido.")

    def generar_aleatorio(self):
        if self.buscando: return
        cantidad_dat = random.randint(8, 12)
        self.arreglo = [random.randint(1, 99) for _ in range(cantidad_dat)]
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def ordenar_arreglo(self):
        if self.buscando or not self.arreglo: return
        self.arreglo.sort()
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def limpiar_arreglo(self):
        if self.buscando: return
        self.arreglo.clear()
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def eliminar_indice(self, idx_dat):
        if self.buscando: return
        self.arreglo.pop(idx_dat)
        self.dibujar_arreglo()
        self.actualizar_estadisticas()
        self.resetear_metricas()

    def dibujar_arreglo(self):
        for widget_dat in self.frame_arreglo.winfo_children():
            widget_dat.destroy()
        self.cajas_elementos.clear()

        if not self.arreglo:
            self._mostrar_placeholder_vacio()
            return

        contenedor_dat = tk.Frame(self.frame_arreglo, bg=CTE_BG_CARD)
        contenedor_dat.pack(expand=True)

        for idx_dat, num_dat in enumerate(self.arreglo):
            bg_celda_dat = CTE_BG_SOFT_PURPLE if idx_dat % 2 == 0 else CTE_BG_SOFT_BLUE
            borde_celda_dat = CTE_PURPLE_PASTEL if idx_dat % 2 == 0 else CTE_BLUE_PASTEL

            celda_dat = tk.Frame(contenedor_dat, bg=bg_celda_dat, highlightthickness=1, highlightbackground=borde_celda_dat, cursor="hand2")
            celda_dat.pack(side="left", padx=4)

            lbl_num_dat = tk.Label(celda_dat, text=str(num_dat), font=("Consolas", 12, "bold"), bg=bg_celda_dat, fg=CTE_TEXT_DARK, width=3, pady=6)
            lbl_num_dat.pack()

            lbl_idx_dat = tk.Label(celda_dat, text=f"[{idx_dat}]", font=("Consolas", 8, "bold"), bg="#FFFFFF", fg=CTE_TEXT_MUTED, width=5)
            lbl_idx_dat.pack()

            celda_dat.bind("<Button-1>", lambda e_dat, i=idx_dat: self.eliminar_indice(i))
            lbl_num_dat.bind("<Button-1>", lambda e_dat, i=idx_dat: self.eliminar_indice(i))
            lbl_idx_dat.bind("<Button-1>", lambda e_dat, i=idx_dat: self.eliminar_indice(i))

            self.cajas_elementos.append((celda_dat, lbl_num_dat, bg_celda_dat, borde_celda_dat))

    def resetear_metricas(self):
        self.lbl_estado.config(text="En espera", fg=CTE_TEXT_MUTED)
        self.lbl_indice.config(text="-")
        self.lbl_iteracion.config(text="0")
        self.lbl_contenido.config(text="-")

    # --- ALGORITMO DE BÚSQUEDA ---
    def iniciar_busqueda(self):
        if self.buscando: return
        if not self.arreglo:
            messagebox.showwarning("Arreglo vacío", "Agregue elementos antes de realizar una búsqueda.")
            return

        val_str_dat = self.entry_buscar.get().strip()
        try:
            valor_buscado_dat = int(val_str_dat)
        except ValueError:
            messagebox.showerror("Error", "Ingrese un número entero válido para buscar.")
            return

        for celda_dat, lbl_num_dat, bg_orig_dat, borde_orig_dat in self.cajas_elementos:
            celda_dat.config(highlightbackground=borde_orig_dat, bg=bg_orig_dat)
            lbl_num_dat.config(bg=bg_orig_dat, fg=CTE_TEXT_DARK)

        self.buscando = True
        self.lbl_estado.config(text="Buscando...", fg="#D97706")
        self.lbl_estado_sistema.config(text="● Ejecutando búsqueda lineal...", fg="#D97706")
        self._paso_busqueda(i=0, iteracion=0, valor=valor_buscado_dat)

    def _paso_busqueda(self, i, iteracion, valor):
        if i >= len(self.arreglo):
            self.lbl_estado.config(text=f"No encontrado ({valor})", fg=CTE_CORAL_ERROR)
            self.lbl_estado_sistema.config(text="● Búsqueda finalizada: Sin coincidencias", fg=CTE_CORAL_ERROR)
            self.lbl_indice.config(text="-1")
            self.lbl_iteracion.config(text=str(iteracion))
            self.lbl_contenido.config(text="N/A")
            
            # Registrar en historial
            self.historial_busquedas.insert(0, f"Búsqueda: {valor} ➔ No encontrado (Pasos: {iteracion})")
            self.actualizar_historial_ui()
            self.buscando = False
            return

        iteracion += 1
        self.lbl_iteracion.config(text=str(iteracion))
        self.lbl_indice.config(text=str(i))
        self.lbl_contenido.config(text=f"arreglo[{i}] = {self.arreglo[i]}")

        celda_actual_dat, lbl_actual_dat, _, _ = self.cajas_elementos[i]
        celda_actual_dat.config(highlightbackground=CTE_YELLOW_SCAN, bg="#FEF3C7")
        lbl_actual_dat.config(bg="#FEF3C7", fg="#B45309")

        if self.arreglo[i] == valor:
            celda_actual_dat.config(highlightbackground=CTE_MINT_SUCCESS, bg="#D1FAE5")
            lbl_actual_dat.config(bg="#D1FAE5", fg="#047857")
            
            self.lbl_estado.config(text=f"¡Encontrado!", fg=CTE_MINT_SUCCESS)
            self.lbl_estado_sistema.config(text=f"● ¡Valor {valor} localizado en índice {i}!", fg=CTE_MINT_SUCCESS)
            
            # Registrar en historial
            self.historial_busquedas.insert(0, f"Búsqueda: {valor} ➔ Encontrado en índice [{i}] (Pasos: {iteracion})")
            self.actualizar_historial_ui()
            self.buscando = False
            return
        else:
            delay_dat = self.velocidad.get()
            self.root.after(delay_dat, lambda: self._desmarcar_y_continuar(i, iteracion, valor))

    def _desmarcar_y_continuar(self, i, iteracion, valor):
        celda_prev_dat, lbl_prev_dat, _, _ = self.cajas_elementos[i]
        celda_prev_dat.config(highlightbackground="#CBD5E1", bg="#F8FAFC")
        lbl_prev_dat.config(bg="#F8FAFC", fg="#94A3B8")

        self._paso_busqueda(i + 1, iteracion, valor)

    def actualizar_historial_ui(self):
        self.listbox_historial.delete(0, tk.END)
        for item_dat in self.historial_busquedas:
            self.listbox_historial.insert(tk.END, item_dat)

if __name__ == "__main__":
    root_dat = tk.Tk()
    app_dat = BuscadorPastelApp(root_dat)
    root_dat.mainloop()
