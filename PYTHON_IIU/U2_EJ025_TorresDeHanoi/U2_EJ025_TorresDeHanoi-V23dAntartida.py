import math
import os
import random
import struct
import tempfile
import tkinter as tk
import wave

try:
    import winsound

    CTE_HAS_WINSOUND = True
except ImportError:
    CTE_HAS_WINSOUND = False


class TorresHanoiPastel3D:
    def __init__(self, root_dat):
        self.root = root_dat
        self.root.title("Torres de Hanoi 3D - Antartida, Pinguino Bonis y Nueva Musica")
        self.root.geometry("1200x740")
        self.root.minsize(1020, 650)
        self.root.configure(bg="#F2FAFF")

        # Paleta pastel antartica (hielo, rosa polar, lila aurora, menta glacial)
        self.bg_main = "#F2FAFF"
        self.bg_panel = "#DCEEFB"
        self.bg_canvas = "#F7FCFF"
        self.bg_side = "#EEF7FE"
        self.accent_rose = "#F06292"
        self.accent_lilac = "#9575CD"
        self.accent_mint = "#26A69A"
        self.accent_peach = "#FF9E80"
        self.accent_sky = "#5C9CE6"
        self.text_ink = "#243B53"
        self.rod_pastel = "#7EC8E3"
        self.base_pastel = "#B8E1FF"

        # Paleta de discos cilindricos 3D: (cuerpo cilindrico, sombra 3D, tapa superior iluminada)
        self.disk_3d_palette = [
            ("#FF9EBB", "#CC5E80", "#FFE0EA"),
            ("#B3E5FC", "#6BA8C7", "#E6F7FF"),
            ("#FFD180", "#C98D34", "#FFF0CC"),
            ("#A5F3E3", "#58A899", "#E0FCF6"),
            ("#E1BEE7", "#9C6EA6", "#F8ECFA"),
            ("#C5CAE9", "#7E85B5", "#EAEDFF"),
            ("#FFCCBC", "#C48774", "#FFE9E0"),
            ("#F48FB1", "#B35275", "#FFD6E5"),
            ("#80DEEA", "#4397A3", "#D4F8FC"),
            ("#Dcedc8", "#8EA872", "#F3FAEB"),
        ]

        self.confetti_colors = [
            "#FF80AB",
            "#80DEEA",
            "#CE93D8",
            "#FFD180",
            "#A5F3E3",
            "#90CAF9",
            "#F48FB1",
        ]

        self.num_disks = 3
        self.towers = {"A": [], "B": [], "C": []}
        self.disk_items = {}
        self.disk_to_tower = {}
        self.moves_queue = []
        self.trace_steps = []
        self.manual_history = []
        self.trace_cards = []
        self.active_trace_idx = 0
        self.move_count = 0
        self.is_animating = False
        self.auto_mode = False
        self.victory_shown = False
        self.sound_enabled = True
        self.music_enabled = True
        self.music_wav_path = None
        self.job_id = None
        self.ambient_id = None

        self.char_x = 180.0
        self.char_y = 480.0
        self.hop_phase = 0.0
        self.current_hop = 0.0
        self.tail_phase = 0.0
        self.aurora_phase = 0.0
        self.blink_timer = 0
        self.is_blinking = False
        self.celebrate_hop = 0.0
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.hover_tower = None
        self.confetti_particles = []

        self.clouds = [
            {"x": 120.0, "y": 48.0, "speed": 0.42, "scale": 1.0},
            {"x": 420.0, "y": 38.0, "speed": 0.30, "scale": 0.85},
            {"x": 690.0, "y": 56.0, "speed": 0.48, "scale": 1.1},
        ]
        self.snowflakes = [
            {
                "x": random.uniform(20.0, 760.0),
                "y": random.uniform(10.0, 420.0),
                "r": random.uniform(2.0, 4.3),
                "vy": random.uniform(0.9, 2.2),
                "sway": random.uniform(0.0, math.pi * 2.0),
                "speed_sway": random.uniform(0.04, 0.09),
            }
            for _ in range(36)
        ]

        self._build_ui()
        self._bind_mouse_events()
        self._init_background_music()
        self.root.protocol("WM_DELETE_WINDOW", self._on_close)
        self.root.after(50, self.prepare_session)
        self._start_ambient_loop()

    def _build_new_music_wav(self, filepath_dat):
        """Genera una nueva melodia cristalina antartica en bucle."""
        sample_rate_dat = 22050
        note_dur_dat = 0.21
        samples_per_note_dat = int(sample_rate_dat * note_dur_dat)

        # Nueva melodia alegre estilo carillon polar (Do mayor / La menor / Fa mayor / Sol mayor)
        melody_dat = [
            523.25, 659.25, 783.99, 1046.50, 880.00, 783.99,
            659.25, 880.00, 783.99, 659.25, 587.33, 659.25,
            698.46, 880.00, 1046.50, 987.77, 880.00, 698.46,
            783.99, 987.77, 1174.66, 1046.50, 783.99, 659.25,
        ]

        frames_dat = bytearray()
        for freq_dat in melody_dat:
            for i_dat in range(samples_per_note_dat):
                t_dat = i_dat / sample_rate_dat
                env_dat = math.sin(math.pi * (i_dat / samples_per_note_dat)) ** 0.85
                val_dat = (
                    0.55 * math.sin(2.0 * math.pi * freq_dat * t_dat)
                    + 0.30 * math.sin(2.0 * math.pi * (freq_dat * 2.0) * t_dat)
                    + 0.15 * math.sin(2.0 * math.pi * (freq_dat * 0.5) * t_dat)
                )
                sample_dat = int(max(-1.0, min(1.0, val_dat * env_dat * 0.12)) * 32767)
                frames_dat.extend(struct.pack("<h", sample_dat))

        with wave.open(filepath_dat, "wb") as wf_dat:
            wf_dat.setnchannels(1)
            wf_dat.setsampwidth(2)
            wf_dat.setframerate(sample_rate_dat)
            wf_dat.writeframes(bytes(frames_dat))

    def _init_background_music(self):
        if not CTE_HAS_WINSOUND:
            return
        try:
            fd_dat, path_dat = tempfile.mkstemp(suffix=".wav", prefix="hanoi_antartida_music_")
            os.close(fd_dat)
            self._build_new_music_wav(path_dat)
            self.music_wav_path = path_dat
            if self.music_enabled:
                self._play_background_music()
        except OSError:
            self.music_wav_path = None

    def _play_background_music(self):
        if not CTE_HAS_WINSOUND or not self.music_wav_path or not os.path.exists(self.music_wav_path):
            return
        try:
            winsound.PlaySound(
                self.music_wav_path,
                winsound.SND_FILENAME | winsound.SND_LOOP | winsound.SND_ASYNC,
            )
        except RuntimeError:
            pass

    def _stop_background_music(self):
        if not CTE_HAS_WINSOUND:
            return
        try:
            winsound.PlaySound(None, winsound.SND_PURGE)
        except RuntimeError:
            pass

    def toggle_music(self):
        self.music_enabled = not self.music_enabled
        if self.music_enabled:
            self.music_btn.config(text="Musica: ON", bg="#7E57C2")
            self._play_background_music()
        else:
            self.music_btn.config(text="Musica: OFF", bg="#90A4AE")
            self._stop_background_music()

    def _on_close(self):
        self._stop_background_music()
        if self.music_wav_path and os.path.exists(self.music_wav_path):
            try:
                os.remove(self.music_wav_path)
            except OSError:
                pass
        self.root.destroy()

    def _play_tone(self, freq_dat, duration_ms_dat):
        if not self.sound_enabled or not CTE_HAS_WINSOUND:
            return
        if self.auto_mode and self.num_disks >= 8:
            return
        try:
            winsound.Beep(int(freq_dat), int(duration_ms_dat))
        except RuntimeError:
            pass

    def _play_victory_fanfare(self):
        if not self.sound_enabled or not CTE_HAS_WINSOUND:
            return
        notes_dat = [(523, 105), (659, 105), (784, 105), (1046, 210)]
        for idx_dat, (freq_dat, dur_dat) in enumerate(notes_dat):
            self.root.after(idx_dat * 120, lambda f_dat=freq_dat, d_dat=dur_dat: self._play_tone(f_dat, d_dat))

    def toggle_sound(self):
        self.sound_enabled = not self.sound_enabled
        if self.sound_enabled:
            self.sound_btn.config(text="Sonido: ON", bg="#26A69A")
            self._play_tone(660, 80)
        else:
            self.sound_btn.config(text="Sonido: OFF", bg="#90A4AE")

    def _build_ui(self):
        header_dat = tk.Frame(self.root, bg=self.bg_panel, pady=10, padx=20)
        header_dat.pack(fill="x")

        tk.Label(
            header_dat,
            text="Torres de Hanoi 3D - Antartida & Pinguino (1 a 20 Discos)",
            font=("TkDefaultFont", 14, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
        ).pack(side="left")

        right_hdr_dat = tk.Frame(header_dat, bg=self.bg_panel)
        right_hdr_dat.pack(side="right")

        self.counter_lbl = tk.Label(
            right_hdr_dat,
            text="Paso: 0 / 7",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#5E35B1",
        )
        self.counter_lbl.pack(side="left", padx=(0, 10))

        self.music_btn = tk.Button(
            right_hdr_dat,
            text="Musica: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#7E57C2",
            fg="white",
            activebackground="#5E35B1",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_music,
        )
        self.music_btn.pack(side="left", padx=(0, 6))

        self.sound_btn = tk.Button(
            right_hdr_dat,
            text="Sonido: ON",
            font=("TkDefaultFont", 9, "bold"),
            bg="#26A69A",
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=9,
            pady=4,
            command=self.toggle_sound,
        )
        self.sound_btn.pack(side="left", padx=(0, 6))

        tk.Button(
            right_hdr_dat,
            text="Manual de Usuario",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_sky,
            fg="white",
            activebackground="#4285D4",
            activeforeground="white",
            relief="flat",
            padx=10,
            pady=4,
            command=self.open_user_manual,
        ).pack(side="left")

        controls_dat = tk.Frame(self.root, bg=self.bg_main, pady=8, padx=20)
        controls_dat.pack(fill="x")

        tk.Label(
            controls_dat,
            text="Discos (1-20):",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.disk_var = tk.IntVar(value=3)
        self.disk_spin = tk.Spinbox(
            controls_dat,
            from_=1,
            to=20,
            width=4,
            textvariable=self.disk_var,
            font=("TkDefaultFont", 10),
            bg="#FFFFFF",
            fg=self.text_ink,
            command=self.on_disk_change,
        )
        self.disk_spin.pack(side="left", padx=(0, 12))

        tk.Label(
            controls_dat,
            text="Velocidad:",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_main,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 5))

        self.speed_var = tk.IntVar(value=450)
        self.speed_scale = tk.Scale(
            controls_dat,
            from_=50,
            to=1100,
            resolution=50,
            orient="horizontal",
            variable=self.speed_var,
            bg=self.bg_main,
            fg=self.text_ink,
            highlightthickness=0,
            troughcolor="#B8E1FF",
            length=115,
        )
        self.speed_scale.pack(side="left", padx=(0, 12))

        self.auto_btn = tk.Button(
            controls_dat,
            text="Auto",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_rose,
            fg="white",
            activebackground=self.accent_lilac,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.toggle_auto,
        )
        self.auto_btn.pack(side="left", padx=3)

        self.step_btn = tk.Button(
            controls_dat,
            text="Siguiente Paso",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_mint,
            fg="white",
            activebackground="#00897B",
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.run_single_step,
        )
        self.step_btn.pack(side="left", padx=3)

        self.reset_btn = tk.Button(
            controls_dat,
            text="Reiniciar",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.accent_lilac,
            fg="white",
            activebackground=self.accent_rose,
            activeforeground="white",
            relief="flat",
            padx=12,
            pady=5,
            command=self.prepare_session,
        )
        self.reset_btn.pack(side="left", padx=3)

        main_body_dat = tk.Frame(self.root, bg=self.bg_main, padx=20)
        main_body_dat.pack(fill="both", expand=True, pady=(0, 8))

        left_pane_dat = tk.Frame(main_body_dat, bg=self.bg_main)
        left_pane_dat.pack(side="left", fill="both", expand=True, padx=(0, 12))

        self.canvas = tk.Canvas(
            left_pane_dat,
            bg=self.bg_canvas,
            highlightbackground="#90CAF9",
            highlightthickness=2,
            cursor="hand2",
        )
        self.canvas.pack(fill="both", expand=True)

        move_bar_dat = tk.Frame(
            left_pane_dat,
            bg=self.bg_side,
            pady=6,
            padx=10,
            highlightbackground="#90CAF9",
            highlightthickness=1,
        )
        move_bar_dat.pack(fill="x", pady=(6, 0))

        tk.Label(
            move_bar_dat,
            text="Desplazar Pinguino:",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.bg_side,
            fg=self.text_ink,
        ).pack(side="left", padx=(0, 6))

        btn_style_dat = {
            "font": ("TkDefaultFont", 9, "bold"),
            "fg": "white",
            "relief": "flat",
            "padx": 8,
            "pady": 3,
        }

        tk.Button(
            move_bar_dat, text="Izquierda", bg=self.accent_lilac,
            command=lambda: self.nudge_character(-28), **btn_style_dat
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar_dat, text="Derecha", bg=self.accent_lilac,
            command=lambda: self.nudge_character(28), **btn_style_dat
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar_dat, text="Subir", bg=self.accent_peach,
            command=lambda: self.adjust_lift(16), **btn_style_dat
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar_dat, text="Bajar", bg=self.accent_peach,
            command=lambda: self.adjust_lift(-16), **btn_style_dat
        ).pack(side="left", padx=(2, 10))

        tk.Button(
            move_bar_dat, text="Ir Torre A", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("A"), **btn_style_dat
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar_dat, text="Ir Torre B", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("B"), **btn_style_dat
        ).pack(side="left", padx=2)

        tk.Button(
            move_bar_dat, text="Ir Torre C", bg=self.accent_rose,
            command=lambda: self.select_and_go_tower("C"), **btn_style_dat
        ).pack(side="left", padx=2)

        manual_bar_dat = tk.Frame(
            left_pane_dat,
            bg="#E3F2FD",
            pady=6,
            padx=10,
            highlightbackground="#80DEEA",
            highlightthickness=1,
        )
        manual_bar_dat.pack(fill="x", pady=(4, 0))

        tk.Label(
            manual_bar_dat,
            text="Modo Manual:",
            font=("TkDefaultFont", 9, "bold"),
            bg="#E3F2FD",
            fg="#1565C0",
        ).pack(side="left", padx=(0, 6))

        self.tower_var = tk.StringVar(value="A")
        for t_name_dat in ("A", "B", "C"):
            tk.Radiobutton(
                manual_bar_dat,
                text=f"Torre {t_name_dat}",
                variable=self.tower_var,
                value=t_name_dat,
                font=("TkDefaultFont", 9, "bold"),
                bg="#E3F2FD",
                fg=self.text_ink,
                selectcolor="#B3E5FC",
                command=lambda name_dat=t_name_dat: self.select_and_go_tower(name_dat),
            ).pack(side="left", padx=3)

        self.pick_btn = tk.Button(
            manual_bar_dat,
            text="Tomar Disco",
            bg="#7E57C2",
            command=self.manual_pick_disk,
            **btn_style_dat,
        )
        self.pick_btn.pack(side="left", padx=(8, 3))

        self.drop_btn = tk.Button(
            manual_bar_dat,
            text="Soltar en Torre",
            bg="#26A69A",
            command=self.manual_drop_disk,
            **btn_style_dat,
        )
        self.drop_btn.pack(side="left", padx=3)

        side_pane_dat = tk.Frame(
            main_body_dat,
            width=360,
            bg=self.bg_side,
            highlightbackground="#90CAF9",
            highlightthickness=2,
        )
        side_pane_dat.pack(side="right", fill="y")
        side_pane_dat.pack_propagate(False)

        tk.Label(
            side_pane_dat,
            text="Prueba de Escritorio (Traza)",
            font=("TkDefaultFont", 11, "bold"),
            bg=self.bg_panel,
            fg="#1B4965",
            pady=8,
        ).pack(fill="x")

        self.trace_canvas = tk.Canvas(
            side_pane_dat,
            bg="#FFFFFF",
            highlightthickness=0,
        )
        self.trace_scrollbar = tk.Scrollbar(
            side_pane_dat,
            orient="vertical",
            command=self.trace_canvas.yview,
        )
        self.trace_inner = tk.Frame(self.trace_canvas, bg="#FFFFFF", padx=8, pady=8)

        self.trace_inner.bind(
            "<Configure>",
            lambda e_dat: self.trace_canvas.configure(scrollregion=self.trace_canvas.bbox("all")),
        )
        self.trace_canvas.create_window((0, 0), window=self.trace_inner, anchor="nw")
        self.trace_canvas.configure(yscrollcommand=self.trace_scrollbar.set)

        self.trace_scrollbar.pack(side="right", fill="y")
        self.trace_canvas.pack(side="left", fill="both", expand=True)

        footer_dat = tk.Frame(self.root, bg=self.bg_panel, pady=8, padx=20)
        footer_dat.pack(fill="x")

        self.status_lbl = tk.Label(
            footer_dat,
            text="Listo en la Antartida. Arrastra un disco 3D superior o guia al pinguino 3D.",
            font=("TkDefaultFont", 10, "bold"),
            bg=self.bg_panel,
            fg=self.text_ink,
        )
        self.status_lbl.pack(anchor="w")

    def _spawn_confetti(self):
        w_can_dat = max(self.canvas.winfo_width(), 760)
        self.confetti_particles = []
        for _ in range(105):
            self.confetti_particles.append(
                {
                    "x": random.uniform(20.0, w_can_dat - 20.0),
                    "y": random.uniform(-220.0, 20.0),
                    "vx": random.uniform(-1.8, 1.8),
                    "vy": random.uniform(2.4, 5.5),
                    "size": random.uniform(6.0, 11.5),
                    "angle": random.uniform(0.0, math.pi * 2.0),
                    "v_angle": random.uniform(-0.24, 0.24),
                    "color": random.choice(self.confetti_colors),
                }
            )

    def _update_confetti(self):
        if not self.confetti_particles:
            return
        w_can_dat = max(self.canvas.winfo_width(), 760)
        h_can_dat = max(self.canvas.winfo_height(), 450)
        for p_dat in self.confetti_particles:
            p_dat["x"] += p_dat["vx"] + math.sin(p_dat["angle"]) * 0.8
            p_dat["y"] += p_dat["vy"]
            p_dat["angle"] += p_dat["v_angle"]
            if p_dat["y"] > h_can_dat + 20:
                p_dat["x"] = random.uniform(20.0, w_can_dat - 20.0)
                p_dat["y"] = random.uniform(-50.0, -10.0)

    def _draw_confetti(self):
        self.canvas.delete("confetti")
        for p_dat in self.confetti_particles:
            cx_dat, cy_dat = p_dat["x"], p_dat["y"]
            r_dat = p_dat["size"] * 0.5
            w_factor_dat = max(0.25, abs(math.cos(p_dat["angle"])))
            rx_dat = r_dat * w_factor_dat
            ry_dat = r_dat * 0.65
            self.canvas.create_rectangle(
                cx_dat - rx_dat, cy_dat - ry_dat, cx_dat + rx_dat, cy_dat + ry_dat,
                fill=p_dat["color"], outline="", tags="confetti"
            )

    def _draw_victory_banner(self):
        self.canvas.delete("victory_banner")
        if not self.victory_shown:
            return

        w_can_dat = max(self.canvas.winfo_width(), 760)
        h_can_dat = max(self.canvas.winfo_height(), 450)
        box_w_dat = min(450.0, w_can_dat * 0.62)
        box_h_dat = 152.0
        x1_dat = (w_can_dat - box_w_dat) / 2.0
        y1_dat = max(26.0, h_can_dat * 0.16)
        x2_dat = x1_dat + box_w_dat
        y2_dat = y1_dat + box_h_dat

        self.canvas.create_rectangle(
            x1_dat + 5, y1_dat + 5, x2_dat + 5, y2_dat + 5,
            fill="#B3E5FC", outline="", tags="victory_banner"
        )
        self.canvas.create_rectangle(
            x1_dat, y1_dat, x2_dat, y2_dat,
            fill="#F7FCFF", outline="#0288D1", width=2.5, tags="victory_banner"
        )
        self.canvas.create_rectangle(
            x1_dat, y1_dat, x2_dat, y1_dat + 34,
            fill="#E1F5FE", outline="#29B6F6", width=1.5, tags="victory_banner"
        )

        self.canvas.create_text(
            (x1_dat + x2_dat) / 2.0,
            y1_dat + 17,
            text="FELICITACIONES - TORRE COMPLETADA",
            font=("TkDefaultFont", 11, "bold"),
            fill="#01579B",
            tags="victory_banner",
        )

        min_moves_dat = (2 ** self.num_disks) - 1
        detail_dat = f"Movimientos realizados: {self.move_count} (Minimo ideal: {min_moves_dat})"
        self.canvas.create_text(
            (x1_dat + x2_dat) / 2.0,
            y1_dat + 66,
            text=detail_dat,
            font=("TkDefaultFont", 10, "bold"),
            fill=self.text_ink,
            tags="victory_banner",
        )
        self.canvas.create_text(
            (x1_dat + x2_dat) / 2.0,
            y1_dat + 92,
            text="El pinguino celebro en la Antartida: todos los discos estan en C.",
            font=("TkDefaultFont", 9),
            fill="#5E35B1",
            tags="victory_banner",
        )

        btn_x1_dat = (x1_dat + x2_dat) / 2.0 - 65
        btn_y1_dat = y1_dat + 112
        btn_x2_dat = (x1_dat + x2_dat) / 2.0 + 65
        btn_y2_dat = y1_dat + 138
        btn_rect_dat = self.canvas.create_rectangle(
            btn_x1_dat, btn_y1_dat, btn_x2_dat, btn_y2_dat,
            fill=self.accent_rose, outline="#AD1457", width=1.5, tags="victory_banner"
        )
        btn_txt_dat = self.canvas.create_text(
            (btn_x1_dat + btn_x2_dat) / 2.0,
            (btn_y1_dat + btn_y2_dat) / 2.0,
            text="Jugar de Nuevo",
            font=("TkDefaultFont", 9, "bold"),
            fill="white",
            tags="victory_banner",
        )
        self.canvas.tag_bind(btn_rect_dat, "<Button-1>", lambda e_dat: self.prepare_session())
        self.canvas.tag_bind(btn_txt_dat, "<Button-1>", lambda e_dat: self.prepare_session())

    def _trigger_victory_celebration(self):
        if self.victory_shown:
            return
        self.victory_shown = True
        self.celebrate_hop = 22.0
        self._spawn_confetti()
        self._play_victory_fanfare()
        self._redraw_frame()

    def _start_ambient_loop(self):
        def tick():
            w_can_dat = max(self.canvas.winfo_width(), 760)
            h_can_dat = max(self.canvas.winfo_height(), 450)
            base_y_dat = self._get_base_y()

            self.aurora_phase += 0.06
            for c_dat in self.clouds:
                c_dat["x"] += c_dat["speed"]
                if c_dat["x"] > w_can_dat + 50:
                    c_dat["x"] = -45.0

            for sf_dat in self.snowflakes:
                sf_dat["sway"] += sf_dat["speed_sway"]
                sf_dat["x"] += math.sin(sf_dat["sway"]) * 0.75
                sf_dat["y"] += sf_dat["vy"]
                if sf_dat["x"] < 0:
                    sf_dat["x"] = w_can_dat - 5.0
                elif sf_dat["x"] > w_can_dat:
                    sf_dat["x"] = 5.0
                if sf_dat["y"] > base_y_dat + 12:
                    sf_dat["x"] = random.uniform(15.0, max(120.0, w_can_dat - 15.0))
                    sf_dat["y"] = random.uniform(-25.0, -5.0)

            self._update_confetti()

            self.tail_phase += 0.30
            if self.celebrate_hop > 0:
                self.celebrate_hop = max(0.0, self.celebrate_hop - 2.0)

            self.blink_timer += 1
            if not self.is_blinking and self.blink_timer > 70:
                self.is_blinking = True
                self.blink_timer = 0
            elif self.is_blinking and self.blink_timer > 4:
                self.is_blinking = False
                self.blink_timer = 0

            if not self.is_animating and not self.dragging_with_mouse:
                self._redraw_frame()

            self.ambient_id = self.root.after(42, tick)

        self.ambient_id = self.root.after(42, tick)

    def _redraw_frame(self):
        self.char_y = self._get_base_y() - 5
        self.draw_scenery_and_towers()
        hop_total_dat = max(self.current_hop, self.celebrate_hop)
        self.draw_character(
            self.char_x,
            self.char_y,
            hop_height=hop_total_dat,
            carrying=self.carrying_disk is not None,
        )
        self._draw_confetti()
        self._draw_victory_banner()

    def _bind_mouse_events(self):
        self.canvas.bind("<ButtonPress-1>", self._on_mouse_down)
        self.canvas.bind("<B1-Motion>", self._on_mouse_drag)
        self.canvas.bind("<ButtonRelease-1>", self._on_mouse_up)

    def _nearest_tower_to_x(self, x_dat):
        rod_x_dat = self._get_rod_x()
        return min(rod_x_dat.keys(), key=lambda name_dat: abs(rod_x_dat[name_dat] - x_dat))

    def _on_mouse_down(self, event_dat):
        if self.is_animating or self.auto_mode:
            return

        if self.carrying_disk is not None and not self.dragging_with_mouse:
            dst = self._nearest_tower_to_x(event_dat.x)
            self.tower_var.set(dst)
            self.manual_drop_disk()
            return

        clicked_dat = self.canvas.find_overlapping(event_dat.x - 2, event_dat.y - 2, event_dat.x + 2, event_dat.y + 2)
        target_disk_dat = None
        for item_id_dat in reversed(clicked_dat):
            for disk_size_dat, parts_dat in self.disk_items.items():
                if item_id_dat in parts_dat:
                    src_tower_dat = self.disk_to_tower.get(disk_size_dat)
                    if src_tower_dat and self.towers[src_tower_dat] and self.towers[src_tower_dat][-1] == disk_size_dat:
                        target_disk_dat = disk_size_dat
                        break
            if target_disk_dat is not None:
                break

        if target_disk_dat is None:
            near_tower_dat = self._nearest_tower_to_x(event_dat.x)
            self.select_and_go_tower(near_tower_dat)
            return

        src_tower_dat = self.disk_to_tower[target_disk_dat]
        self.tower_var.set(src_tower_dat)
        self.carrying_disk = self.towers[src_tower_dat].pop()
        self.disk_to_tower.pop(self.carrying_disk, None)
        self.carrying_from = src_tower_dat
        self.dragging_with_mouse = True
        self.celebrate_hop = 11.0
        self._play_tone(580, 55)

        self._update_mouse_drag_visuals(event_dat.x, event_dat.y)
        self.status_lbl.config(
            text=f"Arrastrando disco 3D {self.carrying_disk} desde Torre {src_tower_dat}... Suelta sobre otra torre."
        )

    def _on_mouse_drag(self, event_dat):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return
        self._update_mouse_drag_visuals(event_dat.x, event_dat.y)

    def _update_mouse_drag_visuals(self, mx_dat, my_dat):
        w_canvas_dat = max(self.canvas.winfo_width(), 760)
        clamped_x_dat = max(45.0, min(w_canvas_dat - 45.0, float(mx_dat)))
        nearest_dat = self._nearest_tower_to_x(clamped_x_dat)
        self.tower_var.set(nearest_dat)
        self.hover_tower = nearest_dat

        dx_dat = (clamped_x_dat - 38.0) - self.char_x
        if abs(dx_dat) > 1.0:
            self.hop_phase += abs(dx_dat) * 0.10
            self.char_x = max(35.0, min(w_canvas_dat - 35.0, clamped_x_dat - 38.0))
        hop_dat = abs(math.sin(self.hop_phase)) * 18.0

        self.draw_scenery_and_towers(floating_x=clamped_x_dat, floating_y=float(my_dat))
        self.draw_character(self.char_x, self.char_y, hop_height=hop_dat, carrying=True)
        self._draw_confetti()
        self._draw_victory_banner()

    def _on_mouse_up(self, event_dat):
        if not self.dragging_with_mouse or self.carrying_disk is None:
            return

        dst = self._nearest_tower_to_x(event_dat.x)
        self.tower_var.set(dst)
        self.hover_tower = None
        disk = self.carrying_disk
        src = self.carrying_from

        self.dragging_with_mouse = False
        self.carrying_disk = None
        self.carrying_from = None
        self.lifted_height = 0.0

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self.towers[src].append(disk)
            self.current_hop = 0.0
            self.celebrate_hop = 6.0
            self._play_tone(240, 120)
            self._redraw_frame()
            self.status_lbl.config(
                text=f"No permitido: el disco {disk} es mas grande que el disco {self.towers[dst][-1]} en Torre {dst}."
            )
            return

        self.towers[dst].append(disk)
        if src != dst:
            self.move_count += 1
            self._play_tone(740, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Mouse Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        total_moves_dat = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {total_moves_dat}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado con el mouse en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} soltado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def open_user_manual(self):
        win_dat = tk.Toplevel(self.root)
        win_dat.title("Manual de Usuario - Torres de Hanoi 3D Antartida")
        win_dat.geometry("560x540")
        win_dat.configure(bg="#F2FAFF")

        tk.Label(
            win_dat,
            text="Manual de Usuario - Torres de Hanoi 3D",
            font=("TkDefaultFont", 13, "bold"),
            bg="#DCEEFB",
            fg="#1B4965",
            pady=10,
        ).pack(fill="x")

        txt_frame_dat = tk.Frame(win_dat, bg="#F2FAFF", padx=14, pady=10)
        txt_frame_dat.pack(fill="both", expand=True)

        scroll_dat = tk.Scrollbar(txt_frame_dat, orient="vertical")
        text_box_dat = tk.Text(
            txt_frame_dat,
            wrap="word",
            font=("TkDefaultFont", 9),
            bg="#F7FCFF",
            fg=self.text_ink,
            padx=10,
            pady=10,
            yscrollcommand=scroll_dat.set,
        )
        scroll_dat.config(command=text_box_dat.yview)

        manual_content_dat = (
            "1. OBJETIVO DEL JUEGO\n"
            "Trasladar todos los discos cilindricos 3D (de 1 hasta 20) desde la Torre A hasta la Torre C:\n"
            "- Solo se puede mover un disco a la vez (el disco superior de cada torre).\n"
            "- Nunca se puede colocar un disco grande encima de uno mas pequeno.\n"
            "- El minimo de movimientos es (2^n) - 1.\n\n"
            "2. TEMATICA ANTARTICA Y PINGUINO 3D\n"
            "- Disfruta de aurora boreal, copos de nieve, icebergs 3D, discos cilindricos y un pinguino 3D animado.\n"
            "- Usa Musica: ON/OFF y Sonido: ON/OFF cuando quieras.\n\n"
            "3. MOVER CON EL MOUSE Y CONTROLES\n"
            "- Arrastra el disco superior de una torre con el clic izquierdo y sueltalo en otra torre.\n"
            "- Usa Auto, Siguiente Paso, Reiniciar o los botones de desplazamiento y modo manual.\n\n"
            "4. CELEBRACION FINAL\n"
            "- Al completar la Torre C aparecen el mensaje de felicitacion, confeti y fanfarria."
        )

        text_box_dat.insert("1.0", manual_content_dat)
        text_box_dat.config(state="disabled")

        scroll_dat.pack(side="right", fill="y")
        text_box_dat.pack(side="left", fill="both", expand=True)

        tk.Button(
            win_dat,
            text="Cerrar",
            font=("TkDefaultFont", 9, "bold"),
            bg=self.accent_rose,
            fg="white",
            relief="flat",
            padx=14,
            pady=5,
            command=win_dat.destroy,
        ).pack(pady=(0, 10))

    def _schedule(self, delay_ms_dat, callback_dat):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
        self.job_id = self.root.after(max(1, int(delay_ms_dat)), callback_dat)

    def on_disk_change(self):
        if not self.is_animating:
            self.prepare_session()

    def _get_rod_x(self):
        w_dat = self.canvas.winfo_width()
        if w_dat < 200:
            w_dat = 760
        return {"A": w_dat * 0.22, "B": w_dat * 0.50, "C": w_dat * 0.78}

    def _get_base_y(self):
        h_dat = self.canvas.winfo_height()
        if h_dat < 200:
            h_dat = 450
        return h_dat - 78

    def _get_rod_top_y(self):
        return 92

    def _get_disk_metrics(self):
        avail_h_dat = max(140, self._get_base_y() - self._get_rod_top_y() - 18)
        slot_h_dat = avail_h_dat / max(1, self.num_disks)
        disk_h_dat = max(7.0, min(23.0, slot_h_dat * 0.78))
        gap_dat = max(1.0, min(3.0, slot_h_dat * 0.18))
        return disk_h_dat, gap_dat

    def draw_scenery_and_towers(self, floating_x=None, floating_y=None):
        self.canvas.delete("scenery")
        self.canvas.delete("disk")
        self.disk_items.clear()
        self.disk_to_tower.clear()

        w_dat = max(self.canvas.winfo_width(), 760)
        h_dat = max(self.canvas.winfo_height(), 450)
        base_y_dat = self._get_base_y()
        rod_top_y_dat = self._get_rod_top_y()
        rod_x_dat = self._get_rod_x()

        # Cielo polar pastel y aurora boreal animada
        wave1_dat = math.sin(self.aurora_phase) * 8.0
        wave2_dat = math.cos(self.aurora_phase * 0.8 + 1.2) * 7.0
        self.canvas.create_polygon(
            0, 18 + wave1_dat,
            w_dat * 0.35, 34 - wave2_dat,
            w_dat * 0.70, 16 + wave1_dat,
            w_dat, 30 - wave2_dat,
            w_dat, 68 - wave1_dat,
            w_dat * 0.65, 52 + wave2_dat,
            w_dat * 0.30, 68 - wave1_dat,
            0, 54 + wave2_dat,
            fill="#D5F5F0", outline="", tags="scenery"
        )
        self.canvas.create_polygon(
            w_dat * 0.12, 26 - wave2_dat,
            w_dat * 0.48, 12 + wave1_dat,
            w_dat * 0.85, 28 - wave2_dat,
            w_dat, 22 + wave1_dat,
            w_dat, 46 - wave2_dat,
            w_dat * 0.78, 52 + wave1_dat,
            w_dat * 0.42, 36 - wave2_dat,
            w_dat * 0.10, 48 + wave1_dat,
            fill="#E8D8FA", outline="", tags="scenery"
        )

        # Icebergs y montanas nevadas 3D al fondo
        horizon_y_dat = base_y_dat - 4
        icebergs_dat = [
            (w_dat * 0.08, horizon_y_dat, 75, 86, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (w_dat * 0.36, horizon_y_dat, 65, 68, "#D4EFFA", "#A3D7F0", "#F2FBFF"),
            (w_dat * 0.65, horizon_y_dat, 82, 78, "#CBEAF7", "#99D1EB", "#EBF8FF"),
            (w_dat * 0.90, horizon_y_dat, 70, 92, "#C2E4F5", "#8BC7E6", "#EBF8FF"),
        ]
        for ix_dat, iy_dat, iw_dat, ih_dat, front_ice_dat, side_ice_dat, hi_ice_dat in icebergs_dat:
            peak_x_dat = ix_dat + math.sin(self.aurora_phase * 0.5 + ix_dat * 0.01) * 2.5
            peak_y_dat = iy_dat - ih_dat
            # Cara derecha sombreada del iceberg 3D
            self.canvas.create_polygon(
                peak_x_dat, peak_y_dat,
                ix_dat + iw_dat * 0.58, iy_dat,
                ix_dat, iy_dat,
                fill=side_ice_dat, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Cara frontal iluminada del iceberg 3D
            self.canvas.create_polygon(
                peak_x_dat, peak_y_dat,
                ix_dat, iy_dat,
                ix_dat - iw_dat * 0.56, iy_dat,
                fill=front_ice_dat, outline="#7FB3D5", width=1.2, tags="scenery"
            )
            # Reflejo nevado en la cumbre
            self.canvas.create_polygon(
                peak_x_dat, peak_y_dat + 4,
                peak_x_dat + iw_dat * 0.12, peak_y_dat + ih_dat * 0.32,
                peak_x_dat - iw_dat * 0.14, peak_y_dat + ih_dat * 0.30,
                fill=hi_ice_dat, outline="", tags="scenery"
            )

        # Nubes polares esponjosas flotantes
        for c_dat in self.clouds:
            cx_dat, cy_dat, sc_dat = c_dat["x"], c_dat["y"], c_dat["scale"]
            self.canvas.create_oval(cx_dat - 26 * sc_dat, cy_dat - 11 * sc_dat, cx_dat + 10 * sc_dat, cy_dat + 13 * sc_dat, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(cx_dat - 8 * sc_dat, cy_dat - 18 * sc_dat, cx_dat + 22 * sc_dat, cy_dat + 11 * sc_dat, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")
            self.canvas.create_oval(cx_dat + 10 * sc_dat, cy_dat - 9 * sc_dat, cx_dat + 35 * sc_dat, cy_dat + 13 * sc_dat, fill="#FFFFFF", outline="#D6EAF8", width=1, tags="scenery")

        # Copos de nieve animados cayendo
        for sf_dat in self.snowflakes:
            sx_dat = (sf_dat["x"] / 760.0) * w_dat if w_dat != 760 else sf_dat["x"]
            sy_dat = sf_dat["y"]
            r_dat = sf_dat["r"]
            self.canvas.create_oval(
                sx_dat - r_dat, sy_dat - r_dat, sx_dat + r_dat, sy_dat + r_dat,
                fill="#FFFFFF", outline="#B3E5FC", width=0.8, tags="scenery"
            )

        # Banquisa / suelo nevado antartico en perspectiva 3D
        self.canvas.create_rectangle(0, base_y_dat + 10, w_dat, h_dat, fill="#E3F4FC", outline="", tags="scenery")
        self.canvas.create_line(0, base_y_dat + 10, w_dat, base_y_dat + 10, fill="#81D4FA", width=2, tags="scenery")

        # Base principal de hielo 3D (bloque frontal + cara superior nevada)
        bx1_dat, bx2_dat = w_dat * 0.07, w_dat * 0.93
        self.canvas.create_rectangle(
            bx1_dat, base_y_dat + 6, bx2_dat, base_y_dat + 18,
            fill="#89C4E1", outline="#1B4965", width=1, tags="scenery"
        )
        self.canvas.create_polygon(
            bx1_dat + 10, base_y_dat - 4,
            bx2_dat - 10, base_y_dat - 4,
            bx2_dat, base_y_dat + 6,
            bx1_dat, base_y_dat + 6,
            fill="#F2FBFF", outline="#4FC3F7", width=1.5, tags="scenery"
        )

        # Varillas cilindricas 3D polares
        for name_dat, x_dat in rod_x_dat.items():
            is_sel_dat = name_dat == self.tower_var.get()
            is_hover_dat = name_dat == self.hover_tower
            main_col_dat = "#9575CD" if is_hover_dat else ("#7E57C2" if is_sel_dat else "#81D4FA")
            shade_col_dat = "#5E35B1" if is_hover_dat else ("#512DA8" if is_sel_dat else "#4FC3F7")
            hi_col_dat = "#EDE7F6" if (is_hover_dat or is_sel_dat) else "#E1F5FE"

            # Sombra eliptica en la base para cada torre
            self.canvas.create_oval(
                x_dat - 28, base_y_dat - 1, x_dat + 28, base_y_dat + 10,
                fill="#A8D5E8", outline="", tags="scenery"
            )
            # Base cilindrica de la varilla
            self.canvas.create_oval(
                x_dat - 6, base_y_dat - 1, x_dat + 6, base_y_dat + 5,
                fill=shade_col_dat, outline="#1B4965", width=1.1, tags="scenery"
            )
            # Cuerpo cilindrico de la varilla
            self.canvas.create_rectangle(
                x_dat - 6, rod_top_y_dat, x_dat + 6, base_y_dat + 2,
                fill=main_col_dat, outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_rectangle(
                x_dat + 1, rod_top_y_dat, x_dat + 6, base_y_dat + 2,
                fill=shade_col_dat, outline="", tags="scenery"
            )
            self.canvas.create_line(
                x_dat - 3, rod_top_y_dat + 2, x_dat - 3, base_y_dat,
                fill=hi_col_dat, width=2, tags="scenery"
            )
            # Remate superior esferico 3D (cristalito de hielo/rosa pastel)
            self.canvas.create_oval(
                x_dat - 8, rod_top_y_dat - 9, x_dat + 8, rod_top_y_dat + 6,
                fill="#F48FB1" if not (is_sel_dat or is_hover_dat) else "#FF80AB",
                outline="#1B4965", width=1.2, tags="scenery"
            )
            self.canvas.create_oval(
                x_dat - 5, rod_top_y_dat - 7, x_dat - 1, rod_top_y_dat - 3,
                fill="#FFFFFF", outline="", tags="scenery"
            )
            self.canvas.create_text(
                x_dat,
                base_y_dat + 30,
                text=f"Torre {name_dat}",
                font=("TkDefaultFont", 10, "bold"),
                fill="#5E35B1" if (is_sel_dat or is_hover_dat) else self.text_ink,
                tags="scenery",
            )

        disk_h_dat, gap_dat = self._get_disk_metrics()
        for name_dat, stack_dat in self.towers.items():
            x_dat = rod_x_dat[name_dat]
            for level_dat, disk_size_dat in enumerate(stack_dat):
                self.disk_to_tower[disk_size_dat] = name_dat
                self._create_3d_disk(disk_size_dat, x_dat, base_y_dat, level_dat, disk_h_dat, gap_dat)

        if self.carrying_disk is not None:
            sel_x_dat = rod_x_dat[self.tower_var.get()] if floating_x is None else floating_x
            fy_dat = (
                max(22.0, rod_top_y_dat - 26 - self.lifted_height * 0.4)
                if floating_y is None
                else max(18.0, min(base_y_dat - disk_h_dat - 6, floating_y - disk_h_dat / 2))
            )
            self._create_floating_3d_disk(self.carrying_disk, sel_x_dat, fy_dat, disk_h_dat)

    def _disk_coords(self, disk_size_dat, center_x_dat, base_y_dat, level_dat, disk_h_dat=23.0, gap_dat=3.0):
        max_w_dat = 162
        min_w_dat = 48
        if self.num_disks == 1:
            width = 110
        else:
            ratio_dat = (disk_size_dat - 1) / (self.num_disks - 1)
            width = min_w_dat + ratio_dat * (max_w_dat - min_w_dat)

        y2_dat = base_y_dat - (level_dat * (disk_h_dat + gap_dat))
        y1_dat = y2_dat - disk_h_dat
        x1_dat = center_x_dat - width / 2
        x2_dat = center_x_dat + width / 2
        return x1_dat, y1_dat, x2_dat, y2_dat

    def _paint_3d_disk_box(self, x1_dat, y1_dat, x2_dat, y2_dat, disk_size_dat, is_floating=False):
        """Dibuja un disco cilindrico 3D en perspectiva isometrica con tapa superior, cuerpo y sombra."""
        front_col_dat, shade_col_dat, top_col_dat = self.disk_3d_palette[(disk_size_dat - 1) % len(self.disk_3d_palette)]
        h_box_dat = max(5.0, y2_dat - y1_dat)
        w_box_dat = max(20.0, x2_dat - x1_dat)
        cx_dat = (x1_dat + x2_dat) / 2.0

        ry_dat = min(6.5, max(2.2, h_box_dat * 0.30))
        body_top_dat = y1_dat + ry_dat * 0.45
        body_bot_dat = y2_dat - ry_dat * 0.45
        if body_bot_dat <= body_top_dat + 1.5:
            body_top_dat = y1_dat + 1.0
            body_bot_dat = y2_dat - 1.0

        outline_col_dat = "#5E35B1" if is_floating else "#1B4965"
        outline_w_dat = 1.8 if (is_floating or self.num_disks <= 12) else 1.1

        # 1. Sombra proyectada debajo del cilindro 3D
        shadow_offset_dat = 6.0 if is_floating else 2.5
        shadow_id_dat = self.canvas.create_oval(
            x1_dat + 3, body_bot_dat + shadow_offset_dat - ry_dat * 0.4,
            x2_dat + 4, body_bot_dat + shadow_offset_dat + ry_dat * 1.1,
            fill="#B7DDF0", outline="", tags="disk"
        )

        # 2. Base curva inferior del cilindro (elipse)
        bot_oval_id_dat = self.canvas.create_oval(
            x1_dat, body_bot_dat - ry_dat,
            x2_dat, body_bot_dat + ry_dat,
            fill=shade_col_dat, outline=outline_col_dat, width=outline_w_dat, tags="disk"
        )

        # 3. Cuerpo lateral del cilindro 3D
        body_rect_id_dat = self.canvas.create_rectangle(
            x1_dat, body_top_dat,
            x2_dat, body_bot_dat,
            fill=front_col_dat, outline="", tags="disk"
        )
        shade_rect_id_dat = self.canvas.create_rectangle(
            cx_dat + w_box_dat * 0.14, body_top_dat,
            x2_dat, body_bot_dat,
            fill=shade_col_dat, outline="", tags="disk"
        )
        spec_rect_id_dat = self.canvas.create_rectangle(
            x1_dat + w_box_dat * 0.14, body_top_dat,
            x1_dat + w_box_dat * 0.25, body_bot_dat,
            fill=top_col_dat, outline="", tags="disk"
        )
        left_edge_dat = self.canvas.create_line(
            x1_dat, body_top_dat, x1_dat, body_bot_dat,
            fill=outline_col_dat, width=outline_w_dat, tags="disk"
        )
        right_edge_dat = self.canvas.create_line(
            x2_dat, body_top_dat, x2_dat, body_bot_dat,
            fill=outline_col_dat, width=outline_w_dat, tags="disk"
        )

        # 4. Cara superior eliptica iluminada (tapa 3D del disco)
        top_oval_id_dat = self.canvas.create_oval(
            x1_dat, body_top_dat - ry_dat,
            x2_dat, body_top_dat + ry_dat,
            fill=top_col_dat, outline=outline_col_dat, width=outline_w_dat, tags="disk"
        )

        # 5. Orificio central 3D por donde pasa la varilla
        hole_rx_dat = min(10.0, w_box_dat * 0.14)
        hole_ry_dat = max(1.2, ry_dat * 0.42)
        hole_id_dat = self.canvas.create_oval(
            cx_dat - hole_rx_dat, body_top_dat - hole_ry_dat,
            cx_dat + hole_rx_dat, body_top_dat + hole_ry_dat,
            fill=shade_col_dat, outline=outline_col_dat, width=1.0, tags="disk"
        )

        txt_id_dat = None
        if h_box_dat >= 11:
            font_sz_dat = 8 if h_box_dat >= 16 else 7
            txt_y_dat = max(body_top_dat + ry_dat * 0.55, (body_top_dat + body_bot_dat) / 2.0 + 1.0)
            txt_id_dat = self.canvas.create_text(
                cx_dat,
                txt_y_dat,
                text=str(disk_size_dat),
                font=("TkDefaultFont", font_sz_dat, "bold"),
                fill="#243B53",
                tags="disk",
            )
        return (
            body_rect_id_dat,
            bot_oval_id_dat,
            shade_rect_id_dat,
            spec_rect_id_dat,
            left_edge_dat,
            right_edge_dat,
            top_oval_id_dat,
            hole_id_dat,
            shadow_id_dat,
            txt_id_dat,
        )

    def _create_3d_disk(self, disk_size_dat, center_x_dat, base_y_dat, level_dat, disk_h_dat, gap_dat):
        x1_dat, y1_dat, x2_dat, y2_dat = self._disk_coords(disk_size_dat, center_x_dat, base_y_dat, level_dat, disk_h_dat, gap_dat)
        self.disk_items[disk_size_dat] = self._paint_3d_disk_box(x1_dat, y1_dat, x2_dat, y2_dat, disk_size_dat, is_floating=False)

    def _create_floating_3d_disk(self, disk_size_dat, center_x_dat, y1_dat, disk_h_dat):
        max_w_dat = 162
        min_w_dat = 48
        if self.num_disks == 1:
            width = 110
        else:
            ratio_dat = (disk_size_dat - 1) / (self.num_disks - 1)
            width = min_w_dat + ratio_dat * (max_w_dat - min_w_dat)
        x1_dat = center_x_dat - width / 2
        x2_dat = center_x_dat + width / 2
        y2_dat = y1_dat + disk_h_dat
        self.disk_items[disk_size_dat] = self._paint_3d_disk_box(x1_dat, y1_dat, x2_dat, y2_dat, disk_size_dat, is_floating=True)

    def draw_character(self, x_dat, y_dat, hop_height=0.0, carrying=False):
        """Dibuja un pinguino 3D bien bonis y animado con gorrito pastel, bufanda y aletas."""
        self.canvas.delete("character")
        py_dat = y_dat - hop_height - self.lifted_height
        squash_dat = max(0.0, 1.0 - hop_height / 24.0) * 2.2
        waddle_dat = math.sin(self.hop_phase * 2.2) * 3.5
        flap_dat = math.sin(self.tail_phase * 1.4) * (10.0 if carrying else 5.5)

        # 1. Sombra eliptica en la nieve
        shadow_rx_dat = max(12.0, 21.0 - hop_height * 0.35)
        self.canvas.create_oval(
            x_dat - shadow_rx_dat, y_dat + 14, x_dat + shadow_rx_dat, y_dat + 22,
            fill="#A8D5E8", outline="", tags="character"
        )

        # 2. Patitas anaranjadas 3D animadas
        foot_lift_dat = min(5.0, hop_height * 0.28)
        self.canvas.create_oval(
            x_dat - 14 - waddle_dat, py_dat + 11 - foot_lift_dat,
            x_dat - 2 - waddle_dat, py_dat + 19 - foot_lift_dat,
            fill="#FFA726", outline="#E65100", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            x_dat + 3 + waddle_dat, py_dat + 11 - foot_lift_dat,
            x_dat + 15 + waddle_dat, py_dat + 19 - foot_lift_dat,
            fill="#FFB74D", outline="#E65100", width=1.3, tags="character"
        )

        # 3. Cuerpo 3D redondeado del pinguino (sombra azul noche + cuerpo + barriguita crema/blanca)
        bx1_dat = x_dat - 16 - squash_dat * 0.4
        by1_dat = py_dat - 14 + squash_dat * 0.5
        bx2_dat = x_dat + 16 + squash_dat * 0.4
        by2_dat = py_dat + 13

        # Profundidad 3D lateral
        self.canvas.create_oval(
            bx1_dat + 2, by1_dat + 1, bx2_dat + 3, by2_dat + 1,
            fill="#1A2B42", outline="", tags="character"
        )
        self.canvas.create_oval(
            bx1_dat, by1_dat, bx2_dat, by2_dat,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Barriguita 3D suave
        self.canvas.create_oval(
            x_dat - 10, py_dat - 8, x_dat + 11, py_dat + 11,
            fill="#F7FCFF", outline="#B0BEC5", width=1.0, tags="character"
        )
        # Brillo lateral en el lomo del pinguino
        self.canvas.create_oval(
            bx1_dat + 2, by1_dat + 3, bx1_dat + 8, by2_dat - 4,
            fill="#4A6572", outline="", tags="character"
        )

        # 4. Bufanda pastel bonis con colita que ondea
        self.canvas.create_oval(
            x_dat - 14, py_dat - 15, x_dat + 14, py_dat - 8,
            fill="#FF80AB", outline="#AD1457", width=1.3, tags="character"
        )
        self.canvas.create_polygon(
            x_dat - 9, py_dat - 11,
            x_dat - 19, py_dat - 4 + flap_dat * 0.35,
            x_dat - 11, py_dat - 2 + flap_dat * 0.35,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # 5. Cabeza 3D tierna del pinguino
        head_bob_dat = math.sin(self.tail_phase * 0.9) * 1.4
        hx_dat = x_dat + 2
        hy_dat = py_dat - 24 + head_bob_dat

        self.canvas.create_oval(
            hx_dat - 14, hy_dat - 12, hx_dat + 15, hy_dat + 11,
            fill="#2C3E50", outline="#102030", width=1.5, tags="character"
        )
        # Carita clara en forma de corazon/ovalada
        self.canvas.create_oval(
            hx_dat - 9, hy_dat - 7, hx_dat + 12, hy_dat + 9,
            fill="#FFFFFF", outline="", tags="character"
        )

        # Gorrito pastel con pompón
        self.canvas.create_polygon(
            hx_dat - 13, hy_dat - 7,
            hx_dat + 1, hy_dat - 23,
            hx_dat + 13, hy_dat - 7,
            fill="#BA68C8", outline="#6A1B9A", width=1.3, tags="character"
        )
        self.canvas.create_oval(
            hx_dat - 14, hy_dat - 10, hx_dat + 14, hy_dat - 5,
            fill="#F8BBD0", outline="#AD1457", width=1.1, tags="character"
        )
        self.canvas.create_oval(
            hx_dat - 3, hy_dat - 27, hx_dat + 5, hy_dat - 19,
            fill="#FF80AB", outline="#AD1457", width=1.2, tags="character"
        )

        # Mejillas rosadas bien bonis
        self.canvas.create_oval(
            hx_dat - 8, hy_dat + 0, hx_dat - 3, hy_dat + 4,
            fill="#FF80AB", outline="", tags="character"
        )
        self.canvas.create_oval(
            hx_dat + 7, hy_dat + 0, hx_dat + 12, hy_dat + 4,
            fill="#FF80AB", outline="", tags="character"
        )

        # Ojos brillantes con parpadeo
        if self.is_blinking:
            self.canvas.create_line(hx_dat - 6, hy_dat - 2, hx_dat - 1, hy_dat - 2, fill="#102030", width=1.6, tags="character")
            self.canvas.create_line(hx_dat + 4, hy_dat - 2, hx_dat + 9, hy_dat - 2, fill="#102030", width=1.6, tags="character")
        else:
            self.canvas.create_oval(hx_dat - 6, hy_dat - 5, hx_dat - 1, hy_dat + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(hx_dat - 5, hy_dat - 4, hx_dat - 3, hy_dat - 2, fill="#FFFFFF", outline="", tags="character")
            self.canvas.create_oval(hx_dat + 4, hy_dat - 5, hx_dat + 9, hy_dat + 1, fill="#102030", outline="", tags="character")
            self.canvas.create_oval(hx_dat + 5, hy_dat - 4, hx_dat + 7, hy_dat - 2, fill="#FFFFFF", outline="", tags="character")

        # Piquito anaranjado 3D
        self.canvas.create_polygon(
            hx_dat - 2, hy_dat + 1,
            hx_dat + 6, hy_dat + 1,
            hx_dat + 2, hy_dat + 6,
            fill="#FF9800", outline="#E65100", width=1.1, tags="character"
        )

        # 6. Aletas 3D animadas (se levantan mas si lleva un disco o celebra)
        if carrying or self.celebrate_hop > 2.0:
            left_tip_y_dat = py_dat - 22 - flap_dat * 0.4
            right_tip_y_dat = py_dat - 24 + flap_dat * 0.4
        else:
            left_tip_y_dat = py_dat + 5 + flap_dat * 0.6
            right_tip_y_dat = py_dat + 5 - flap_dat * 0.6

        # Aleta izquierda
        self.canvas.create_polygon(
            x_dat - 14, py_dat - 7,
            x_dat - 25, left_tip_y_dat,
            x_dat - 13, py_dat + 4,
            fill="#2C3E50", outline="#102030", width=1.3, tags="character"
        )
        # Aleta derecha
        self.canvas.create_polygon(
            x_dat + 14, py_dat - 7,
            x_dat + 25, right_tip_y_dat,
            x_dat + 13, py_dat + 4,
            fill="#37474F", outline="#102030", width=1.3, tags="character"
        )

    def nudge_character(self, dx_dat):
        if self.is_animating:
            return
        w_dat = max(self.canvas.winfo_width(), 760)
        self.char_x = max(35.0, min(w_dat - 35.0, self.char_x + dx_dat))
        self.current_hop = 12.0
        self.celebrate_hop = 9.0
        self._play_tone(520, 40)
        self._redraw_frame()
        self._schedule(140, lambda: setattr(self, "current_hop", 0.0))

    def adjust_lift(self, dy_dat):
        if self.is_animating:
            return
        self.lifted_height = max(0.0, min(90.0, self.lifted_height + dy_dat))
        self.current_hop = 7.0
        self._play_tone(600, 40)
        self._redraw_frame()
        self._schedule(120, lambda: setattr(self, "current_hop", 0.0))

    def select_and_go_tower(self, tower_name_dat):
        if self.is_animating:
            return
        self.tower_var.set(tower_name_dat)
        rod_x_dat = self._get_rod_x()
        self.char_x = rod_x_dat[tower_name_dat] - 38
        self.current_hop = 15.0
        self.celebrate_hop = 11.0
        self._play_tone(560, 45)
        self._redraw_frame()
        self._schedule(160, lambda: setattr(self, "current_hop", 0.0))

    def manual_pick_disk(self):
        if self.is_animating or self.auto_mode:
            return
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Ya tienes un disco levantado. Usa 'Soltar en Torre' o suelta el mouse.")
            return
        t_name_dat = self.tower_var.get()
        if not self.towers[t_name_dat]:
            self.status_lbl.config(text=f"La Torre {t_name_dat} no tiene discos para tomar.")
            self._play_tone(260, 90)
            return

        self.carrying_disk = self.towers[t_name_dat].pop()
        self.carrying_from = t_name_dat
        self.celebrate_hop = 11.0
        self._play_tone(620, 60)
        self._redraw_frame()
        self.status_lbl.config(
            text=f"Disco {self.carrying_disk} tomado de Torre {t_name_dat}. Elige torre destino y pulsa 'Soltar en Torre'."
        )

    def manual_drop_disk(self):
        if self.is_animating or self.auto_mode or self.carrying_disk is None:
            return
        dst = self.tower_var.get()
        disk = self.carrying_disk
        src = self.carrying_from

        if self.towers[dst] and self.towers[dst][-1] < disk:
            self._play_tone(240, 120)
            self.status_lbl.config(
                text=f"Movimiento no valido: no puedes poner el disco {disk} sobre el disco {self.towers[dst][-1]}."
            )
            return

        self.towers[dst].append(disk)
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0

        if src != dst:
            self.move_count += 1
            self._play_tone(760, 65)
            self.manual_history.append(
                {
                    "step": self.move_count,
                    "desc": f"Manual Disco {disk}: {src} -> {dst}",
                    "A": list(self.towers["A"]),
                    "B": list(self.towers["B"]),
                    "C": list(self.towers["C"]),
                }
            )
            self._append_manual_trace_card(self.manual_history[-1])

        total_moves_dat = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {total_moves_dat}")
        self.current_hop = 0.0
        self.celebrate_hop = 13.0
        self._redraw_frame()

        if len(self.towers["C"]) == self.num_disks:
            self._trigger_victory_celebration()
            self.status_lbl.config(
                text=f"Felicitaciones. Completado manualmente en {self.move_count} movimientos."
            )
        else:
            self.status_lbl.config(
                text=f"Disco 3D {disk} colocado en Torre {dst} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
            )

    def hanoi_recursivo(self, n_dat, origen_dat, auxiliar_dat, destino_dat):
        if n_dat == 1:
            self.moves_queue.append((1, origen_dat, destino_dat))
            return
        self.hanoi_recursivo(n_dat - 1, origen_dat, destino_dat, auxiliar_dat)
        self.moves_queue.append((n_dat, origen_dat, destino_dat))
        self.hanoi_recursivo(n_dat - 1, auxiliar_dat, origen_dat, destino_dat)

    def _clear_trace_inner(self):
        for widget_dat in self.trace_inner.winfo_children():
            widget_dat.destroy()
        self.trace_cards.clear()

    def _add_trace_card(self, step_num_dat, desc_dat, a_txt_dat, b_txt_dat, c_txt_dat, highlight=False):
        card_bg_dat = "#B3E5FC" if highlight else ("#F0F9FF" if step_num_dat % 2 == 1 else "#FFFFFF")
        border_fg_dat = "#0288D1" if highlight else "#90CAF9"

        card_dat = tk.Frame(
            self.trace_inner,
            bg=card_bg_dat,
            padx=8,
            pady=5,
            highlightbackground=border_fg_dat,
            highlightthickness=1,
        )
        card_dat.pack(fill="x", pady=2)

        title_lbl_dat = tk.Label(
            card_dat,
            text=f"Paso {step_num_dat}: {desc_dat}" if step_num_dat > 0 else f"Inicio: {desc_dat}",
            font=("TkDefaultFont", 9, "bold"),
            bg=card_bg_dat,
            fg=self.text_ink,
            anchor="w",
        )
        title_lbl_dat.pack(fill="x")

        towers_lbl_dat = tk.Label(
            card_dat,
            text=f"A:{a_txt_dat} | B:{b_txt_dat} | C:{c_txt_dat}",
            font=("TkFixedFont", 8),
            bg=card_bg_dat,
            fg="#334E68",
            anchor="w",
            wraplength=310,
            justify="left",
        )
        towers_lbl_dat.pack(fill="x")
        self.trace_cards.append((card_dat, title_lbl_dat, towers_lbl_dat))
        return card_dat

    def _fmt_stack(self, stack_dat):
        if len(stack_dat) <= 8:
            return str(stack_dat)
        return f"[{stack_dat[0]}..{stack_dat[-1]} ({len(stack_dat)}d)]"

    def _init_trace_view(self):
        self._clear_trace_inner()
        self.active_trace_idx = 0

        if self.num_disks <= 7:
            sim_dat = {
                "A": list(range(self.num_disks, 0, -1)),
                "B": [],
                "C": [],
            }
            self.trace_steps = [
                {
                    "step": 0,
                    "desc": "Estado inicial",
                    "A": self._fmt_stack(sim_dat["A"]),
                    "B": self._fmt_stack(sim_dat["B"]),
                    "C": self._fmt_stack(sim_dat["C"]),
                }
            ]
            for idx_dat, (disk, src, dst) in enumerate(self.moves_queue, start=1):
                sim_dat[dst].append(sim_dat[src].pop())
                self.trace_steps.append(
                    {
                        "step": idx_dat,
                        "desc": f"Disco {disk}: {src} -> {dst}",
                        "A": self._fmt_stack(sim_dat["A"]),
                        "B": self._fmt_stack(sim_dat["B"]),
                        "C": self._fmt_stack(sim_dat["C"]),
                    }
                )
            for idx_dat, item_dat in enumerate(self.trace_steps):
                self._add_trace_card(
                    item_dat["step"], item_dat["desc"], item_dat["A"], item_dat["B"], item_dat["C"], highlight=(idx_dat == 0)
                )
        else:
            total_moves_dat = (2 ** self.num_disks) - 1
            self.trace_steps = []
            self._add_trace_card(
                0,
                f"Inicio ({self.num_disks} discos, min {total_moves_dat} pasos)",
                self._fmt_stack(self.towers["A"]),
                "[]",
                "[]",
                highlight=True,
            )

    def _highlight_trace_step(self, step_num_dat, disk=None, src=None, dst=None):
        if self.num_disks <= 7 and 0 <= step_num_dat < len(self.trace_cards):
            prev_idx_dat = self.active_trace_idx
            if 0 <= prev_idx_dat < len(self.trace_cards):
                p_card_dat, p_t_dat, p_w_dat = self.trace_cards[prev_idx_dat]
                p_bg_dat = "#F0F9FF" if prev_idx_dat % 2 == 1 else "#FFFFFF"
                p_card_dat.config(bg=p_bg_dat, highlightbackground="#90CAF9")
                p_t_dat.config(bg=p_bg_dat)
                p_w_dat.config(bg=p_bg_dat)

            card_dat, t_lbl_dat, w_lbl_dat = self.trace_cards[step_num_dat]
            card_dat.config(bg="#B3E5FC", highlightbackground="#0288D1")
            t_lbl_dat.config(bg="#B3E5FC")
            w_lbl_dat.config(bg="#B3E5FC")
            self.active_trace_idx = step_num_dat

            self.trace_inner.update_idletasks()
            frac_dat = min(1.0, max(0.0, (step_num_dat / max(1, len(self.trace_cards))) - 0.15))
            self.trace_canvas.yview_moveto(frac_dat)
        elif disk is not None:
            if len(self.trace_cards) > 40:
                self._clear_trace_inner()
            self._add_trace_card(
                step_num_dat,
                f"Disco {disk}: {src} -> {dst}",
                self._fmt_stack(self.towers["A"]),
                self._fmt_stack(self.towers["B"]),
                self._fmt_stack(self.towers["C"]),
                highlight=True,
            )
            self.trace_inner.update_idletasks()
            self.trace_canvas.yview_moveto(1.0)

    def _append_manual_trace_card(self, item_dat):
        self._add_trace_card(
            item_dat["step"],
            item_dat["desc"],
            self._fmt_stack(item_dat["A"]),
            self._fmt_stack(item_dat["B"]),
            self._fmt_stack(item_dat["C"]),
            highlight=True,
        )
        self.trace_inner.update_idletasks()
        self.trace_canvas.yview_moveto(1.0)

    def prepare_session(self):
        if self.job_id is not None:
            try:
                self.root.after_cancel(self.job_id)
            except tk.TclError:
                pass
            self.job_id = None

        self.auto_mode = False
        self.is_animating = False
        self.victory_shown = False
        self.confetti_particles.clear()
        self.carrying_disk = None
        self.carrying_from = None
        self.dragging_with_mouse = False
        self.lifted_height = 0.0
        self.current_hop = 0.0
        self.celebrate_hop = 10.0
        self.hover_tower = None
        self.manual_history.clear()
        self.auto_btn.config(text="Auto", bg=self.accent_rose)

        try:
            n_dat = int(self.disk_var.get())
            n_dat = max(1, min(20, n_dat))
        except ValueError:
            n_dat = 3
        self.disk_var.set(n_dat)
        self.num_disks = n_dat

        self.towers = {
            "A": list(range(self.num_disks, 0, -1)),
            "B": [],
            "C": [],
        }
        self.moves_queue.clear()
        self.hanoi_recursivo(self.num_disks, "A", "B", "C")
        self.move_count = 0

        total_moves_dat = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: 0 / {total_moves_dat}")
        self.status_lbl.config(
            text=f"Listo en la Antartida con {self.num_disks} discos 3D (minimo {total_moves_dat} pasos)."
        )
        self.step_btn.config(state="normal")
        self.disk_spin.config(state="normal")

        self._init_trace_view()

        self.root.update_idletasks()
        rod_x_dat = self._get_rod_x()
        self.char_x = rod_x_dat[self.tower_var.get()] - 38
        self._redraw_frame()

    def toggle_auto(self):
        if self.carrying_disk is not None:
            self.status_lbl.config(text="Primero suelta el disco que llevas.")
            return

        if self.auto_mode:
            self.auto_mode = False
            self.auto_btn.config(text="Auto", bg=self.accent_rose)
            if not self.is_animating and self.moves_queue:
                self.step_btn.config(state="normal")
            return

        if not self.moves_queue and self.move_count > 0:
            self.prepare_session()

        self.auto_mode = True
        self.auto_btn.config(text="Pausar", bg="#D81B60")
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        if not self.is_animating:
            self.run_single_step()

    def run_single_step(self):
        if self.is_animating or not self.moves_queue or self.carrying_disk is not None:
            return

        self.is_animating = True
        self.victory_shown = False
        self.lifted_height = 0.0
        self.step_btn.config(state="disabled")
        self.disk_spin.config(state="disabled")

        disk, src, dst = self.moves_queue.pop(0)
        self.move_count += 1
        total_moves_dat = (2 ** self.num_disks) - 1
        self.counter_lbl.config(text=f"Paso: {self.move_count} / {total_moves_dat}")
        self.status_lbl.config(
            text=f"Paso {self.move_count}: El pinguino 3D lleva el disco {disk} de {src} a {dst}..."
        )
        self._highlight_trace_step(self.move_count, disk=disk, src=src, dst=dst)

        self._hop_to_tower(src, lambda: self._hop_carry_to_tower(disk, src, dst))

    def _anim_steps_and_delay(self):
        if self.auto_mode and self.num_disks >= 9:
            return 3, max(1, int(self.speed_var.get() / 80))
        if self.auto_mode and self.num_disks >= 6:
            return 6, max(4, int(self.speed_var.get() / 45))
        return 14, max(12, int(self.speed_var.get() / 30))

    def _hop_to_tower(self, tower_name_dat, on_arrived_dat):
        self.hover_tower = tower_name_dat
        rod_x_dat = self._get_rod_x()
        target_x_dat = rod_x_dat[tower_name_dat] - 38
        start_x_dat = self.char_x
        steps_dat, delay_dat = self._anim_steps_and_delay()

        def frame(i_dat):
            if i_dat <= steps_dat:
                t_dat = i_dat / steps_dat
                self.char_x = start_x_dat + (target_x_dat - start_x_dat) * t_dat
                self.hop_phase += 0.42
                hop_dat = abs(math.sin(t_dat * math.pi * 3.0)) * 21.0
                self.current_hop = hop_dat
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=hop_dat, carrying=False)
                self._draw_confetti()
                self._schedule(delay_dat, lambda: frame(i_dat + 1))
            else:
                self.char_x = target_x_dat
                self.current_hop = 0.0
                self.draw_scenery_and_towers()
                self.draw_character(self.char_x, self.char_y, hop_height=0.0, carrying=False)
                self._draw_confetti()
                on_arrived_dat()

        frame(0)

    def _hop_carry_to_tower(self, disk, src, dst):
        self.hover_tower = dst
        disk_h_dat, gap_dat = self._get_disk_metrics()
        rod_x_dat = self._get_rod_x()
        base_y_dat = self._get_base_y()

        src_level_dat = len(self.towers[src]) - 1
        x1_dat, y1_dat, x2_dat, _ = self._disk_coords(disk, rod_x_dat[src], base_y_dat, src_level_dat, disk_h_dat, gap_dat)
        w_dat = x2_dat - x1_dat

        moved_disk_dat = self.towers[src].pop()

        dest_cx_dat = rod_x_dat[dst]
        dest_level_dat = len(self.towers[dst])
        _, dest_y1_dat, _, _ = self._disk_coords(moved_disk_dat, dest_cx_dat, base_y_dat, dest_level_dat, disk_h_dat, gap_dat)

        carry_y_dat = max(24.0, self._get_rod_top_y() - 24.0)
        steps_dat, delay_dat = self._anim_steps_and_delay()

        target_char_x_dat = dest_cx_dat - 38
        start_char_x_dat = self.char_x
        start_cx_dat = rod_x_dat[src]

        def frame(i_dat):
            if i_dat <= steps_dat:
                t_dat = i_dat / steps_dat
                self.char_x = start_char_x_dat + (target_char_x_dat - start_char_x_dat) * t_dat
                self.hop_phase += 0.42
                hop_dat = abs(math.sin(t_dat * math.pi * 3.0)) * 22.0
                self.current_hop = hop_dat

                if t_dat < 0.35:
                    sub_t_dat = t_dat / 0.35
                    ncx_dat = start_cx_dat
                    ny1_dat = y1_dat + (carry_y_dat - y1_dat) * sub_t_dat
                elif t_dat < 0.75:
                    sub_t_dat = (t_dat - 0.35) / 0.40
                    ncx_dat = start_cx_dat + (dest_cx_dat - start_cx_dat) * sub_t_dat
                    ny1_dat = carry_y_dat
                else:
                    sub_t_dat = (t_dat - 0.75) / 0.25
                    ncx_dat = dest_cx_dat
                    ny1_dat = carry_y_dat + (dest_y1_dat - carry_y_dat) * sub_t_dat

                self.draw_scenery_and_towers()
                self._paint_3d_disk_box(
                    ncx_dat - w_dat / 2, ny1_dat, ncx_dat + w_dat / 2, ny1_dat + disk_h_dat, moved_disk_dat, is_floating=True
                )
                self.draw_character(self.char_x, self.char_y, hop_height=hop_dat, carrying=True)
                self._draw_confetti()
                self._schedule(delay_dat, lambda: frame(i_dat + 1))
            else:
                self.towers[dst].append(moved_disk_dat)
                self.hover_tower = None
                self.current_hop = 0.0
                self.celebrate_hop = 13.0
                self._play_tone(720, 50)
                self._redraw_frame()
                self.is_animating = False

                self.status_lbl.config(
                    text=f"Paso {self.move_count} | A={len(self.towers['A'])}d, B={len(self.towers['B'])}d, C={len(self.towers['C'])}d"
                )

                if not self.moves_queue:
                    self.auto_mode = False
                    self.auto_btn.config(text="Auto", bg=self.accent_rose)
                    self.step_btn.config(state="disabled")
                    self.disk_spin.config(state="normal")
                    self._trigger_victory_celebration()
                    self.status_lbl.config(
                        text=f"Felicitaciones. Completado en {self.move_count} pasos."
                    )
                elif self.auto_mode:
                    pause_ms_dat = 1 if self.num_disks >= 9 else max(60, int(self.speed_var.get() * 0.25))
                    self._schedule(pause_ms_dat, self.run_single_step)
                else:
                    self.step_btn.config(state="normal")

        frame(0)


if __name__ == "__main__":
    root_dat = tk.Tk()
    app_dat = TorresHanoiPastel3D(root_dat)
    root_dat.mainloop()