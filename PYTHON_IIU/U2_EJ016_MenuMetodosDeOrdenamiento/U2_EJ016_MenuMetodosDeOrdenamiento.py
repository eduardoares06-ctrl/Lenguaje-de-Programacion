"""
Visualizador de algoritmos de ordenamiento (tkinter)
- Seleccion, Burbuja, Insercion, Insercion con incremento (Shell) y Quick Sort
- Barras animadas + prueba de escritorio en tabla
- Panel con el codigo C++ del metodo: la linea que se ejecuta se ilumina
- Tonos morados y azules
"""
import random
import re
import tkinter as tk
from tkinter import ttk, messagebox

# ----------------------------------------------------------------------
# Paleta (morados y azules)
# ----------------------------------------------------------------------
CTE_BG = "#120e2b"          # fondo general
CTE_PANEL = "#1d1744"       # paneles
CTE_PANEL2 = "#2a2060"      # paneles claros
CTE_TXT = "#e8e0ff"         # texto
CTE_MUTED = "#a99ee0"       # texto secundario
CTE_BTN_PURPLE = "#7b2cbf"
CTE_BTN_PURPLE_H = "#9d4edd"
CTE_BTN_BLUE = "#3a5ce5"
CTE_BTN_BLUE_H = "#5b7bff"

CTE_COLORES = {
    "normal": "#4361ee",   # azul
    "cmp": "#a06cd5",      # morado (se compara)
    "swap": "#d8b4fe",     # lila (se mueve / intercambia)
    "pivot": "#5a189a",    # morado oscuro (pivote / menor actual)
    "key": "#90e0ef",      # celeste (clave / posicion actual)
    "sorted": "#48bfe3",   # azul claro (ya ordenado)
}
CTE_LEYENDA = [
    ("normal", "Sin procesar"),
    ("cmp", "Comparando"),
    ("swap", "Intercambio / desplazo"),
    ("pivot", "Pivote / menor"),
    ("key", "Clave / posicion"),
    ("sorted", "Ordenado"),
]


# ----------------------------------------------------------------------
# Codigo C++ que se muestra en el panel (la linea resaltada sigue la ejecucion)
# ----------------------------------------------------------------------
CTE_CODIGO = {
    "Seleccion": """void seleccion(int d[], int n) {
    for (int i = 0; i < n - 1; i++) {
        int menor = i;
        for (int j = i + 1; j < n; j++) {
            if (d[j] < d[menor])
                menor = j;
        }
        if (menor != i)
            swap(d[i], d[menor]);
    }
}""",
    "Burbuja": """void burbuja(int d[], int n) {
    for (int p = 1; p < n; p++) {
        bool hubo = false;
        for (int j = 0; j < n - p; j++) {
            if (d[j] > d[j + 1]) {
                swap(d[j], d[j + 1]);
                hubo = true;
            }
        }
        if (!hubo) break;
    }
}""",
    "Insercion": """void insercion(int d[], int n) {
    for (int i = 1; i < n; i++) {
        int clave = d[i];
        int j = i - 1;
        while (j >= 0 && d[j] > clave) {
            d[j + 1] = d[j];
            j--;
        }
        d[j + 1] = clave;
    }
}""",
    "Insercion con incremento": """void shell(int d[], int n) {
    for (int inc = n / 2; inc > 0; inc /= 2) {
        for (int i = inc; i < n; i++) {
            int clave = d[i];
            int j = i;
            while (j >= inc && d[j - inc] > clave) {
                d[j] = d[j - inc];
                j -= inc;
            }
            d[j] = clave;
        }
    }
}""",
    "Quick Sort": """void quickSort(int d[], int ini, int fin) {
    if (ini < fin) {
        int p = particion(d, ini, fin);
        quickSort(d, ini, p - 1);
        quickSort(d, p + 1, fin);
    }
}

int particion(int d[], int ini, int fin) {
    int pivote = d[fin];
    int i = ini - 1;
    for (int j = ini; j < fin; j++) {
        if (d[j] <= pivote) {
            i++;
            swap(d[i], d[j]);
        }
    }
    swap(d[i + 1], d[fin]);
    return i + 1;
}""",
}
CTE_CODIGO = {k_dat: v_dat.split("\n") for k_dat, v_dat in CTE_CODIGO.items()}


# ----------------------------------------------------------------------
# Algoritmos como generadores.
# Cada paso hace: yield (copia_del_arreglo, marcas, fila_de_tabla, linea_cpp)
#   marcas: {indice: rol}   fila: (referencia, comparacion, accion) o None
#   linea_cpp: indice (desde 0) de la linea de CODIGO que se esta ejecutando
# ----------------------------------------------------------------------
def mk(done_dat, *pares_dat):
    m_dat = {k_dat: "sorted" for k_dat in done_dat}
    for idx_dat, rol_dat in pares_dat:
        m_dat[idx_dat] = rol_dat
    return m_dat


def seleccion(a_dat):
    n_dat = len(a_dat)
    yield list(a_dat), {}, None, 0
    done_dat = set()
    for i_dat in range(n_dat - 1):
        ref_dat = f"Pasada {i_dat + 1}"
        m_dat = i_dat
        yield list(a_dat), mk(done_dat, (i_dat, "key")), None, 1
        yield list(a_dat), mk(done_dat, (i_dat, "key")), None, 2
        yield list(a_dat), mk(done_dat, (i_dat, "key")), None, 3
        for j_dat in range(i_dat + 1, n_dat):
            si_dat = a_dat[j_dat] < a_dat[m_dat]
            yield (list(a_dat), mk(done_dat, (i_dat, "key"), (m_dat, "pivot"), (j_dat, "cmp")),
                   (ref_dat, f"{a_dat[j_dat]} < {a_dat[m_dat]}", f"Si: menor en pos {j_dat}" if si_dat else "No"), 4)
            if si_dat:
                m_dat = j_dat
                yield list(a_dat), mk(done_dat, (i_dat, "key"), (m_dat, "pivot")), None, 5
        if m_dat != i_dat:
            yield list(a_dat), mk(done_dat, (i_dat, "key"), (m_dat, "pivot")), None, 7
            a_dat[i_dat], a_dat[m_dat] = a_dat[m_dat], a_dat[i_dat]
            yield (list(a_dat), mk(done_dat, (i_dat, "swap"), (m_dat, "swap")),
                   (ref_dat, "-", f"Intercambio [{i_dat}] <-> [{m_dat}]"), 8)
        else:
            yield list(a_dat), mk(done_dat, (i_dat, "key")), (ref_dat, "-", "Sin intercambio"), 7
        done_dat.add(i_dat)


def burbuja(a_dat):
    n_dat = len(a_dat)
    yield list(a_dat), {}, None, 0
    done_dat = set()
    for p_dat in range(1, n_dat):
        ref_dat = f"Pasada {p_dat}"
        hubo_dat = False
        yield list(a_dat), mk(done_dat), None, 1
        yield list(a_dat), mk(done_dat), None, 2
        yield list(a_dat), mk(done_dat), None, 3
        for j_dat in range(n_dat - p_dat):
            c_dat = f"{a_dat[j_dat]} > {a_dat[j_dat + 1]}"
            if a_dat[j_dat] > a_dat[j_dat + 1]:
                yield list(a_dat), mk(done_dat, (j_dat, "cmp"), (j_dat + 1, "cmp")), None, 4
                a_dat[j_dat], a_dat[j_dat + 1] = a_dat[j_dat + 1], a_dat[j_dat]
                yield (list(a_dat), mk(done_dat, (j_dat, "swap"), (j_dat + 1, "swap")),
                       (ref_dat, c_dat, f"Si: intercambio [{j_dat}] <-> [{j_dat + 1}]"), 5)
                hubo_dat = True
                yield list(a_dat), mk(done_dat, (j_dat, "swap"), (j_dat + 1, "swap")), None, 6
            else:
                yield (list(a_dat), mk(done_dat, (j_dat, "cmp"), (j_dat + 1, "cmp")),
                       (ref_dat, c_dat, "No cambia"), 4)
        done_dat.add(n_dat - p_dat)
        yield list(a_dat), mk(done_dat), None, 9
        if not hubo_dat:
            break


def insercion(a_dat):
    n_dat = len(a_dat)
    yield list(a_dat), {}, None, 0
    done_dat = {0}
    for i_dat in range(1, n_dat):
        ref_dat = f"Pasada {i_dat}"
        clave_dat = a_dat[i_dat]
        j_dat = i_dat - 1
        yield list(a_dat), mk(done_dat, (i_dat, "key")), None, 1
        yield (list(a_dat), mk(done_dat, (i_dat, "key")),
               (ref_dat, f"clave = {clave_dat}", "Tomo la clave"), 2)
        yield list(a_dat), mk(done_dat, (i_dat, "key")), None, 3
        cortado_dat = False
        while j_dat >= 0:
            c_dat = f"{a_dat[j_dat]} > {clave_dat}"
            if a_dat[j_dat] > clave_dat:
                yield list(a_dat), mk(done_dat, (j_dat, "cmp"), (j_dat + 1, "key")), None, 4
                a_dat[j_dat + 1] = a_dat[j_dat]
                yield (list(a_dat), mk(done_dat, (j_dat + 1, "swap"), (j_dat, "cmp")),
                       (ref_dat, c_dat, f"Si: desplazo a pos {j_dat + 1}"), 5)
                yield list(a_dat), mk(done_dat, (j_dat + 1, "swap"), (j_dat, "cmp")), None, 6
                j_dat -= 1
            else:
                yield (list(a_dat), mk(done_dat, (j_dat, "cmp"), (j_dat + 1, "key")),
                       (ref_dat, c_dat, "No: se detiene"), 4)
                cortado_dat = True
                break
        if not cortado_dat:
            yield list(a_dat), mk(done_dat, (j_dat + 1, "key")), None, 4
        a_dat[j_dat + 1] = clave_dat
        yield (list(a_dat), mk(done_dat, (j_dat + 1, "key")),
               (ref_dat, "-", f"Inserta {clave_dat} en pos {j_dat + 1}"), 8)
        done_dat = set(range(i_dat + 1))


def shell(a_dat):
    n_dat = len(a_dat)
    yield list(a_dat), {}, None, 0
    inc_dat = n_dat // 2
    ronda_dat = 0
    while inc_dat > 0:
        ronda_dat += 1
        ref_dat = f"Ronda {ronda_dat} (inc={inc_dat})"
        yield list(a_dat), mk(set()), None, 1
        for i_dat in range(inc_dat, n_dat):
            clave_dat = a_dat[i_dat]
            j_dat = i_dat
            yield list(a_dat), mk(set(), (i_dat, "key")), None, 2
            yield (list(a_dat), mk(set(), (i_dat, "key")),
                   (ref_dat, f"clave = {clave_dat}", f"Tomo la clave de pos {i_dat}"), 3)
            yield list(a_dat), mk(set(), (i_dat, "key")), None, 4
            cortado_dat = False
            while j_dat >= inc_dat:
                c_dat = f"{a_dat[j_dat - inc_dat]} > {clave_dat}"
                if a_dat[j_dat - inc_dat] > clave_dat:
                    yield list(a_dat), mk(set(), (j_dat - inc_dat, "cmp"), (j_dat, "key")), None, 5
                    a_dat[j_dat] = a_dat[j_dat - inc_dat]
                    yield (list(a_dat), mk(set(), (j_dat, "swap"), (j_dat - inc_dat, "cmp")),
                           (ref_dat, c_dat, f"Si: desplazo a pos {j_dat}"), 6)
                    yield list(a_dat), mk(set(), (j_dat, "swap"), (j_dat - inc_dat, "cmp")), None, 7
                    j_dat -= inc_dat
                else:
                    yield (list(a_dat), mk(set(), (j_dat - inc_dat, "cmp"), (j_dat, "key")),
                           (ref_dat, c_dat, "No: se detiene"), 5)
                    cortado_dat = True
                    break
            if not cortado_dat:
                yield list(a_dat), mk(set(), (j_dat, "key")), None, 5
            a_dat[j_dat] = clave_dat
            yield (list(a_dat), mk(set(), (j_dat, "key")),
                   (ref_dat, "-", f"Inserta {clave_dat} en pos {j_dat}"), 9)
        inc_dat //= 2


def _particion(a_dat, lo_dat, hi_dat, done_dat, st_dat):
    st_dat["n"] += 1
    ref_dat = f"Particion {st_dat['n']} [{lo_dat}..{hi_dat}]"
    pivote_dat = a_dat[hi_dat]
    i_dat = lo_dat - 1
    yield list(a_dat), mk(done_dat, (hi_dat, "pivot")), None, 8
    yield (list(a_dat), mk(done_dat, (hi_dat, "pivot")),
           (ref_dat, f"pivote = {pivote_dat}", f"i = {i_dat}"), 9)
    yield list(a_dat), mk(done_dat, (hi_dat, "pivot")), None, 10
    yield list(a_dat), mk(done_dat, (hi_dat, "pivot")), None, 11
    for j_dat in range(lo_dat, hi_dat):
        c_dat = f"{a_dat[j_dat]} <= {pivote_dat}"
        if a_dat[j_dat] <= pivote_dat:
            yield list(a_dat), mk(done_dat, (hi_dat, "pivot"), (j_dat, "cmp")), None, 12
            i_dat += 1
            yield list(a_dat), mk(done_dat, (hi_dat, "pivot"), (i_dat, "key"), (j_dat, "cmp")), None, 13
            a_dat[i_dat], a_dat[j_dat] = a_dat[j_dat], a_dat[i_dat]
            yield (list(a_dat), mk(done_dat, (hi_dat, "pivot"), (i_dat, "swap"), (j_dat, "swap")),
                   (ref_dat, c_dat, f"Si: i={i_dat}, intercambio [{i_dat}] <-> [{j_dat}]"), 14)
        else:
            yield (list(a_dat), mk(done_dat, (hi_dat, "pivot"), (j_dat, "cmp")), (ref_dat, c_dat, "No"), 12)
    p_dat = i_dat + 1
    a_dat[p_dat], a_dat[hi_dat] = a_dat[hi_dat], a_dat[p_dat]
    done_dat.add(p_dat)
    yield (list(a_dat), mk(done_dat, (p_dat, "pivot")),
           (ref_dat, f"P = i+1 = {i_dat}+1 = {p_dat}", f"Intercambio [{p_dat}] <-> [{hi_dat}]"), 17)
    yield list(a_dat), mk(done_dat, (p_dat, "pivot")), None, 18
    return p_dat


def _qs(a_dat, lo_dat, hi_dat, done_dat, st_dat):
    if lo_dat < hi_dat:
        yield list(a_dat), mk(done_dat), None, 1
        yield list(a_dat), mk(done_dat), None, 2
        p_dat = yield from _particion(a_dat, lo_dat, hi_dat, done_dat, st_dat)
        yield list(a_dat), mk(done_dat), None, 3
        yield from _qs(a_dat, lo_dat, p_dat - 1, done_dat, st_dat)
        yield list(a_dat), mk(done_dat), None, 4
        yield from _qs(a_dat, p_dat + 1, hi_dat, done_dat, st_dat)
    elif lo_dat == hi_dat:
        done_dat.add(lo_dat)


def quick(a_dat):
    yield list(a_dat), mk(set()), None, 0
    yield from _qs(a_dat, 0, len(a_dat) - 1, set(), {"n": 0})


CTE_ALGORITMOS = {
    "Seleccion": seleccion,
    "Burbuja": burbuja,
    "Insercion": insercion,
    "Insercion con incremento": shell,
    "Quick Sort": quick,
}


# ----------------------------------------------------------------------
# Interfaz grafica
# ----------------------------------------------------------------------
class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Visualizador de ordenamientos")
        self.geometry("1420x800")
        self.minsize(1100, 680)
        self.configure(bg=CTE_BG)

        self.original = [64, 25, 12, 22, 11]
        self.estado = (list(self.original), {})
        self.gen = None
        self.algo = None
        self.corriendo = False
        self.after_id = None
        self.pasos = 0
        self.botones_algo = {}

        self._estilos()
        self._construir()
        self.mostrar_codigo(None)
        self.dibujar(*self.estado)

    # ---------- construccion ----------
    def _estilos(self):
        st_dat = ttk.Style(self)
        st_dat.theme_use("clam")
        st_dat.configure("Treeview", background=CTE_PANEL, fieldbackground=CTE_PANEL,
                     foreground=CTE_TXT, rowheight=24, borderwidth=0,
                     font=("Consolas", 10))
        st_dat.configure("Treeview.Heading", background=CTE_BTN_PURPLE, foreground="white",
                     font=("Segoe UI", 10, "bold"), relief="flat")
        st_dat.map("Treeview", background=[("selected", CTE_BTN_BLUE)])
        st_dat.map("Treeview.Heading", background=[("active", CTE_BTN_PURPLE_H)])
        st_dat.configure("Vertical.TScrollbar", background=CTE_PANEL2, troughcolor=CTE_PANEL,
                     bordercolor=CTE_PANEL, arrowcolor=CTE_TXT)

    def _boton(self, padre_dat, texto_dat, comando_dat, color_dat, hover_dat, ancho_dat=None):
        b_dat = tk.Button(padre_dat, text=texto_dat, command=comando_dat, bg=color_dat, fg="white",
                      activebackground=hover_dat, activeforeground="white",
                      relief="flat", bd=0, cursor="hand2", padx=12, pady=7,
                      font=("Segoe UI", 10, "bold"), width=ancho_dat)
        b_dat.bind("<Enter>", lambda e_dat: b_dat.config(bg=hover_dat) if b_dat["state"] != "disabled" else None)
        b_dat.bind("<Leave>", lambda e_dat: b_dat.config(bg=b_dat._color))
        b_dat._color = color_dat
        b_dat._hover = hover_dat
        return b_dat

    def _construir(self):
        # Titulo
        tk.Label(self, text="Visualizador de algoritmos de ordenamiento",
                 bg=CTE_BG, fg=CTE_TXT, font=("Segoe UI", 18, "bold")).pack(pady=(12, 2))
        tk.Label(self, text="Elige un metodo y mira como se ordenan las barras y que linea de C++ se ejecuta",
                 bg=CTE_BG, fg=CTE_MUTED, font=("Segoe UI", 10)).pack()

        # Entrada de valores
        f1_dat = tk.Frame(self, bg=CTE_PANEL)
        f1_dat.pack(fill="x", padx=14, pady=(10, 4))
        tk.Label(f1_dat, text="Valores (separados por coma o espacio):", bg=CTE_PANEL,
                 fg=CTE_TXT, font=("Segoe UI", 10)).pack(side="left", padx=(10, 6), pady=10)
        self.entrada = tk.Entry(f1_dat, width=34, bg=CTE_PANEL2, fg="white",
                                insertbackground="white", relief="flat",
                                font=("Consolas", 11))
        self.entrada.insert(0, ", ".join(map(str, self.original)))
        self.entrada.pack(side="left", padx=4, ipady=4)
        self.entrada.bind("<Return>", lambda e_dat: self.cargar())
        self._boton(f1_dat, "Cargar valores", self.cargar, CTE_BTN_BLUE, CTE_BTN_BLUE_H).pack(side="left", padx=6)
        self._boton(f1_dat, "Aleatorio", self.aleatorio, CTE_BTN_PURPLE, CTE_BTN_PURPLE_H).pack(side="left", padx=2)

        # Botones de algoritmos
        f2_dat = tk.Frame(self, bg=CTE_BG)
        f2_dat.pack(fill="x", padx=14, pady=4)
        for k_dat, nombre_dat in enumerate(CTE_ALGORITMOS):
            color_dat, hover_dat = (CTE_BTN_PURPLE, CTE_BTN_PURPLE_H) if k_dat % 2 == 0 else (CTE_BTN_BLUE, CTE_BTN_BLUE_H)
            b_dat = self._boton(f2_dat, nombre_dat, lambda n_dat=nombre_dat: self.iniciar(n_dat), color_dat, hover_dat)
            b_dat.pack(side="left", expand=True, fill="x", padx=3)
            self.botones_algo[nombre_dat] = b_dat

        # Controles
        f3_dat = tk.Frame(self, bg=CTE_BG)
        f3_dat.pack(fill="x", padx=14, pady=4)
        self.b_pausa = self._boton(f3_dat, "Pausar", self.pausar, CTE_PANEL2, CTE_BTN_PURPLE)
        self.b_pausa.pack(side="left", padx=3)
        self.b_paso = self._boton(f3_dat, "Paso a paso", self.un_paso, CTE_PANEL2, CTE_BTN_BLUE)
        self.b_paso.pack(side="left", padx=3)
        self._boton(f3_dat, "Reiniciar", self.reiniciar, CTE_PANEL2, CTE_BTN_PURPLE).pack(side="left", padx=3)
        tk.Label(f3_dat, text="Velocidad:", bg=CTE_BG, fg=CTE_TXT,
                 font=("Segoe UI", 10)).pack(side="left", padx=(24, 4))
        self.vel = tk.Scale(f3_dat, from_=1, to=100, orient="horizontal", length=200,
                            bg=CTE_BG, fg=CTE_TXT, troughcolor=CTE_PANEL2, highlightthickness=0,
                            activebackground=CTE_BTN_PURPLE_H, bd=0)
        self.vel.set(60)
        self.vel.pack(side="left")
        self.lbl_estado = tk.Label(f3_dat, text="Listo", bg=CTE_BG, fg=CTE_MUTED,
                                   font=("Segoe UI", 10, "italic"))
        self.lbl_estado.pack(side="right", padx=8)

        # Cuerpo: izquierda (barras + tabla) y derecha (codigo C++)
        cuerpo_dat = tk.Frame(self, bg=CTE_BG)
        cuerpo_dat.pack(fill="both", expand=True, padx=14, pady=(2, 12))

        der_dat = tk.Frame(cuerpo_dat, bg=CTE_PANEL)
        der_dat.pack(side="right", fill="y", padx=(10, 0))
        izq_dat = tk.Frame(cuerpo_dat, bg=CTE_BG)
        izq_dat.pack(side="left", fill="both", expand=True)

        # --- izquierda: canvas, leyenda, tabla
        self.canvas = tk.Canvas(izq_dat, bg=CTE_PANEL, height=300, highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, pady=(4, 2))
        self.canvas.bind("<Configure>", lambda e_dat: self.dibujar(*self.estado))

        f4_dat = tk.Frame(izq_dat, bg=CTE_BG)
        f4_dat.pack(fill="x")
        for clave_dat, texto_dat in CTE_LEYENDA:
            tk.Label(f4_dat, bg=CTE_COLORES[clave_dat], width=2).pack(side="left", padx=(8, 3), pady=4)
            tk.Label(f4_dat, text=texto_dat, bg=CTE_BG, fg=CTE_MUTED,
                     font=("Segoe UI", 9)).pack(side="left")

        f5_dat = tk.Frame(izq_dat, bg=CTE_BG)
        f5_dat.pack(fill="both", expand=True, pady=(4, 0))
        tk.Label(f5_dat, text="Prueba de escritorio", bg=CTE_BG, fg=CTE_TXT,
                 font=("Segoe UI", 11, "bold")).pack(anchor="w")
        cols_dat = ("paso", "ref", "comp", "accion", "arreglo")
        self.tabla = ttk.Treeview(f5_dat, columns=cols_dat, show="headings", height=7)
        for c_dat, t_dat, w_dat in zip(cols_dat, ("Paso", "Referencia", "Comparacion", "Accion", "Arreglo"),
                           (45, 170, 120, 220, 300)):
            self.tabla.heading(c_dat, text=t_dat)
            self.tabla.column(c_dat, width=w_dat, anchor="w")
        self.tabla.tag_configure("par", background=CTE_PANEL)
        self.tabla.tag_configure("impar", background="#241c52")
        self.tabla.tag_configure("mov", foreground="#d8b4fe")
        sb_dat = ttk.Scrollbar(f5_dat, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=sb_dat.set)
        sb_dat.pack(side="right", fill="y")
        self.tabla.pack(side="left", fill="both", expand=True)

        # --- derecha: codigo C++
        cab_dat = tk.Frame(der_dat, bg=CTE_PANEL)
        cab_dat.pack(fill="x", padx=8, pady=(8, 4))
        self.lbl_codigo = tk.Label(cab_dat, text="Codigo C++", bg=CTE_PANEL, fg=CTE_TXT,
                                   font=("Segoe UI", 11, "bold"))
        self.lbl_codigo.pack(side="left")
        self._boton(cab_dat, "Copiar", self.copiar_codigo, CTE_BTN_BLUE, CTE_BTN_BLUE_H).pack(side="right")

        marco_dat = tk.Frame(der_dat, bg=CTE_PANEL)
        marco_dat.pack(fill="both", expand=True, padx=8, pady=(0, 8))
        self.codigo = tk.Text(marco_dat, width=54, bg="#17123a", fg=CTE_TXT, relief="flat",
                              font=("Consolas", 11), wrap="none", cursor="arrow",
                              padx=6, pady=6, spacing1=2, spacing3=2,
                              selectbackground=CTE_BTN_BLUE, highlightthickness=0)
        sy_dat = ttk.Scrollbar(marco_dat, orient="vertical", command=self.codigo.yview)
        sx_dat = ttk.Scrollbar(marco_dat, orient="horizontal", command=self.codigo.xview)
        self.codigo.configure(yscrollcommand=sy_dat.set, xscrollcommand=sx_dat.set)
        sy_dat.pack(side="right", fill="y")
        sx_dat.pack(side="bottom", fill="x")
        self.codigo.pack(side="left", fill="both", expand=True)
        # etiquetas de color (la ultima creada tiene mayor prioridad)
        self.codigo.tag_configure("num", foreground="#6f64b5")
        self.codigo.tag_configure("kw", foreground="#9d8cff")
        self.codigo.tag_configure("tipo", foreground="#4cc9f0")
        self.codigo.tag_configure("lit", foreground="#d8b4fe")
        self.codigo.tag_configure("actual", background="#6d4aff", foreground="#ffffff")

    # ---------- panel de codigo ----------
    def mostrar_codigo(self, nombre_dat):
        t_dat = self.codigo
        t_dat.config(state="normal")
        t_dat.delete("1.0", "end")
        if nombre_dat is None:
            self.lbl_codigo.config(text="Codigo C++")
            t_dat.insert("1.0", "\n  Elige un metodo para ver\n  su codigo en C++ aqui.\n\n"
                            "  La linea que se esta\n  ejecutando se ilumina.")
            t_dat.tag_add("lit", "1.0", "end")
            t_dat.config(state="disabled")
            return
        self.lbl_codigo.config(text=f"Codigo C++ - {nombre_dat}")
        lineas_dat = CTE_CODIGO[nombre_dat]
        for k_dat, linea_dat in enumerate(lineas_dat, start=1):
            t_dat.insert("end", f"{k_dat:>2}  {linea_dat}\n")
        # colores de sintaxis
        for k_dat, linea_dat in enumerate(lineas_dat, start=1):
            t_dat.tag_add("num", f"{k_dat}.0", f"{k_dat}.2")
            for patron_dat, tag_dat in ((r"\b(for|while|if|else|return|break)\b", "kw"),
                                (r"\b(void|int|bool)\b", "tipo"),
                                (r"\b(true|false)\b|\b\d+\b", "lit")):
                for m_dat in re.finditer(patron_dat, linea_dat):
                    t_dat.tag_add(tag_dat, f"{k_dat}.{m_dat.start() + 4}", f"{k_dat}.{m_dat.end() + 4}")
        t_dat.config(state="disabled")

    def resaltar(self, linea_dat):
        t_dat = self.codigo
        t_dat.tag_remove("actual", "1.0", "end")
        if linea_dat is None:
            return
        n_dat = linea_dat + 1
        t_dat.tag_add("actual", f"{n_dat}.0", f"{n_dat}.end+1c")
        t_dat.see(f"{n_dat}.0")

    def copiar_codigo(self):
        if self.algo is None:
            messagebox.showinfo("Elige un metodo", "Primero pulsa uno de los metodos de ordenamiento.")
            return
        self.clipboard_clear()
        self.clipboard_append("\n".join(CTE_CODIGO[self.algo]))
        self.lbl_estado.config(text="Codigo C++ copiado al portapapeles")

    # ---------- datos ----------
    def _leer_valores(self):
        txt_dat = self.entrada.get().replace(",", " ").split()
        try:
            vals_dat = [int(x_dat) for x_dat in txt_dat]
        except ValueError:
            messagebox.showerror("Valores no validos", "Escribe solo numeros enteros.")
            return None
        if not 2 <= len(vals_dat) <= 30:
            messagebox.showerror("Cantidad no valida", "Ingresa entre 2 y 30 valores.")
            return None
        return vals_dat

    def cargar(self):
        vals_dat = self._leer_valores()
        if vals_dat is None:
            return
        self.original = vals_dat
        self.reiniciar()

    def aleatorio(self):
        n_dat = random.randint(8, 15)
        self.original = random.sample(range(5, 100), n_dat)
        self.entrada.delete(0, "end")
        self.entrada.insert(0, ", ".join(map(str, self.original)))
        self.reiniciar()

    # ---------- dibujo ----------
    def dibujar(self, arr_dat, marcas_dat):
        self.estado = (arr_dat, marcas_dat)
        c_dat = self.canvas
        c_dat.delete("all")
        w_dat, h_dat = c_dat.winfo_width(), c_dat.winfo_height()
        if w_dat < 50 or h_dat < 50 or not arr_dat:
            return
        n_dat = len(arr_dat)
        margen_dat, arriba_dat, abajo_dat = 24, 26, 26
        bw_dat = (w_dat - 2 * margen_dat) / n_dat
        lo_dat, hi_dat = min(arr_dat), max(arr_dat)
        rango_dat = hi_dat - lo_dat + 1
        base_dat = h_dat - abajo_dat
        alto_dat = h_dat - arriba_dat - abajo_dat
        tam_dat = max(7, min(13, int(bw_dat / 3.2)))
        for i_dat, v_dat in enumerate(arr_dat):
            x0_dat = margen_dat + i_dat * bw_dat + bw_dat * 0.08
            x1_dat = margen_dat + (i_dat + 1) * bw_dat - bw_dat * 0.08
            y0_dat = base_dat - alto_dat * (v_dat - lo_dat + 1) / rango_dat
            rol_dat = marcas_dat.get(i_dat, "normal")
            borde_dat = "#ffffff" if rol_dat in ("swap", "pivot", "key") else CTE_COLORES[rol_dat]
            c_dat.create_rectangle(x0_dat, y0_dat, x1_dat, base_dat, fill=CTE_COLORES[rol_dat], outline=borde_dat,
                               width=2 if borde_dat == "#ffffff" else 1)
            c_dat.create_text((x0_dat + x1_dat) / 2, y0_dat - 9, text=str(v_dat), fill=CTE_TXT,
                          font=("Segoe UI", tam_dat, "bold"))
            c_dat.create_text((x0_dat + x1_dat) / 2, base_dat + 12, text=str(i_dat), fill=CTE_MUTED,
                          font=("Segoe UI", max(7, tam_dat - 2)))

    # ---------- ejecucion ----------
    def _cancelar(self):
        if self.after_id is not None:
            self.after_cancel(self.after_id)
            self.after_id = None
        self.corriendo = False

    def _marcar_boton(self, nombre_dat):
        for n_dat, b_dat in self.botones_algo.items():
            b_dat.config(relief="sunken" if n_dat == nombre_dat else "flat")

    def _preparar(self, nombre_dat):
        self._cancelar()
        self.algo = nombre_dat
        self.pasos = 0
        self.tabla.delete(*self.tabla.get_children())
        trabajo_dat = list(self.original)
        self.gen = CTE_ALGORITMOS[nombre_dat](trabajo_dat)
        self.estado = (list(self.original), {})
        self.dibujar(*self.estado)
        self.mostrar_codigo(nombre_dat)
        self._marcar_boton(nombre_dat)
        self.lbl_estado.config(text=f"{nombre_dat}: inicial {self.original}")

    def iniciar(self, nombre_dat):
        self._preparar(nombre_dat)
        self.corriendo = True
        self.b_pausa.config(text="Pausar")
        self._tick()

    def _tick(self):
        if not self.corriendo:
            return
        if self._paso():
            delay_dat = 1060 - self.vel.get() * 10
            self.after_id = self.after(delay_dat, self._tick)

    def _paso(self):
        if self.gen is None:
            return False
        try:
            arr_dat, marcas_dat, fila_dat, linea_dat = next(self.gen)
        except StopIteration:
            self._terminar()
            return False
        self.dibujar(arr_dat, marcas_dat)
        self.resaltar(linea_dat)
        if fila_dat:
            self.pasos += 1
            ref_dat, comp_dat, acc_dat = fila_dat
            n_dat = len(self.tabla.get_children())
            tags = ["par" if n_dat % 2 == 0 else "impar"]
            if any(p_dat in acc_dat for p_dat in ("ntercambio", "splazo", "nserta")):
                tags.append("mov")
            self.tabla.insert("", "end", values=(self.pasos, ref_dat, comp_dat, acc_dat,
                                                 "[" + ", ".join(map(str, arr_dat)) + "]"),
                              tags=tags)
            self.tabla.yview_moveto(1)
            self.lbl_estado.config(text=f"{self.algo}: paso {self.pasos}")
        return True

    def _terminar(self):
        self._cancelar()
        self.gen = None
        arr_dat = self.estado[0]
        self.dibujar(arr_dat, {i_dat: "sorted" for i_dat in range(len(arr_dat))})
        self.resaltar(None)
        self.lbl_estado.config(text=f"{self.algo}: ordenado en {self.pasos} pasos")
        self.b_pausa.config(text="Pausar")

    def pausar(self):
        if self.gen is None:
            return
        if self.corriendo:
            self._cancelar()
            self.b_pausa.config(text="Continuar")
        else:
            self.corriendo = True
            self.b_pausa.config(text="Pausar")
            self._tick()

    def un_paso(self):
        if self.gen is None:
            if self.algo is None:
                messagebox.showinfo("Elige un metodo", "Primero pulsa uno de los metodos de ordenamiento.")
                return
            self._preparar(self.algo)
        if self.corriendo:
            self._cancelar()
            self.b_pausa.config(text="Continuar")
        self._paso()

    def reiniciar(self):
        self._cancelar()
        self.gen = None
        self.algo = None
        self.pasos = 0
        self.tabla.delete(*self.tabla.get_children())
        self._marcar_boton(None)
        self.estado = (list(self.original), {})
        self.dibujar(*self.estado)
        self.mostrar_codigo(None)
        self.lbl_estado.config(text="Listo")
        self.b_pausa.config(text="Pausar")


if __name__ == "__main__":
    App().mainloop()
