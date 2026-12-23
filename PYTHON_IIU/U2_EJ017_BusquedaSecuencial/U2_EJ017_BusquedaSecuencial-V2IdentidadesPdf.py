import os
import random
import tempfile
import tkinter as tk
from tkinter import messagebox, ttk
import unicodedata
import webbrowser

# Generar 100 registros iniciales de manera automática
nombres_base_dat = [
    "María Sofía",
    "Carlos Alberto",
    "Lucía Elena",
    "José Luis",
    "Ana Valeria",
    "Juan Carlos",
    "Rosa María",
    "Pedro Pablo",
    "Carmen Rosa",
    "Luis Alberto",
    "Diana Patricia",
    "Jorge Luis",
    "Miguel Ángel",
    "Rosa Elena",
    "Víctor Manuel",
    "Sofía Isabel",
    "Marco Antonio",
    "Elena Beatriz",
    "Ricardo José",
    "Claudia Patricia",
]
paternos_base_dat = [
    "Pérez",
    "Quispe",
    "Rodríguez",
    "Mamani",
    "Torres",
    "Flores",
    "Rojas",
    "García",
    "Mendoza",
    "Huamán",
    "Silva",
    "Vargas",
    "Ramos",
    "Castro",
    "Morales",
    "Gonzales",
    "Castillo",
    "Chávez",
    "Rivera",
    "Juárez",
]
maternos_base_dat = [
    "Gómez",
    "Huamán",
    "Silva",
    "Mamani",
    "Vargas",
    "Ramos",
    "Castro",
    "Morales",
    "Paredes",
    "Vega",
    "Cáceres",
    "Salas",
    "Medina",
    "Herrera",
    "Campos",
    "Espinoza",
    "Romero",
    "Navarro",
    "Ortega",
    "Pacheco",
]

random.seed(42)
registros_iniciales_dat = []
for _ in range(100):
  dni_dat = f"{random.randint(10, 99)}{random.randint(100000, 999999)}"
  paterno_dat = random.choice(paternos_base_dat)
  materno_dat = random.choice(maternos_base_dat)
  nombre_dat = random.choice(nombres_base_dat)
  registros_iniciales_dat.append(
      {"dni": dni_dat, "paterno": paterno_dat, "materno": materno_dat, "nombre": nombre_dat}
  )


class AppPastelDNI:

  def __init__(self, root_dat):
    self.root = root_dat
    self.root.title("Sistema de Gestión de Identidades - Reportes PDF Nativos")
    self.root.geometry("1060x600")
    self.root.config(bg="#F3E8FF")  # Fondo lavanda pastel

    self.style = ttk.Style()
    if "clam" in self.style.theme_names():
      self.style.theme_use("clam")
    self.configurar_estilos()

    self.registros = list(registros_iniciales_dat)
    self.registro_actual = None

    self.crear_widgets()
    self.cargar_tabla(self.registros)

  def configurar_estilos(self):
    self.style.configure(
        "TButton",
        background="#A78BFA",
        foreground="white",
        font=("Segoe UI", 10, "bold"),
        borderwidth=0,
        relief="flat",
    )
    self.style.map(
        "TButton", background=[("active", "#8B5CF6"), ("pressed", "#7C3AED")]
    )

    self.style.configure(
        "Verde.TButton",
        background="#34D399",
        foreground="#064E3B",
        font=("Segoe UI", 10, "bold"),
        borderwidth=0,
    )
    self.style.map(
        "Verde.TButton",
        background=[("active", "#10B981"), ("pressed", "#059669")],
    )

    # Estilo especial color ámbar/dorado para el botón de PDF
    self.style.configure(
        "PDF.TButton",
        background="#F59E0B",
        foreground="white",
        font=("Segoe UI", 10, "bold"),
        borderwidth=0,
    )
    self.style.map(
        "PDF.TButton",
        background=[("active", "#D97706"), ("pressed", "#B45309")],
    )

    self.style.configure(
        "Treeview",
        background="#FFFFFF",
        foreground="#334155",
        fieldbackground="#FFFFFF",
        font=("Segoe UI", 10),
        rowheight=32,
    )
    self.style.configure(
        "Treeview.Heading",
        background="#C4B5FD",
        foreground="#4C1D95",
        font=("Segoe UI", 10, "bold"),
    )
    self.style.map(
        "Treeview",
        background=[("selected", "#EDE9FE")],
        foreground=[("selected", "#1E1B4B")],
    )

  def limpiar_acentos(self, texto_dat):
    nfkd_form_dat = unicodedata.normalize("NFKD", str(texto_dat))
    return "".join([c_dat for c_dat in nfkd_form_dat if not unicodedata.combining(c_dat)]).lower()

  def crear_widgets(self):
    main_frame_dat = tk.Frame(self.root, bg="#F3E8FF", padx=15, pady=15)
    main_frame_dat.pack(fill=tk.BOTH, expand=True)

    lbl_titulo_dat = tk.Label(
        main_frame_dat,
        text=(
            "✨ Panel de Control, Búsqueda Alfabética y Reportes PDF Nativos ✨"
        ),
        bg="#F3E8FF",
        fg="#6D28D9",
        font=("Segoe UI", 15, "bold"),
    )
    lbl_titulo_dat.pack(anchor=tk.W, pady=(0, 10))

    # --- BARRA DE BÚSQUEDA Y ACCIONES ---
    card_busqueda_dat = tk.Frame(
        main_frame_dat,
        bg="#FFFFFF",
        highlightbackground="#DDD6FE",
        highlightthickness=2,
        padx=12,
        pady=10,
    )
    card_busqueda_dat.pack(fill=tk.X, pady=(0, 10))

    lbl_buscar_dat = tk.Label(
        card_busqueda_dat,
        text="Buscar Apellido:",
        bg="#FFFFFF",
        fg="#7C3AED",
        font=("Segoe UI", 10, "bold"),
    )
    lbl_buscar_dat.pack(side=tk.LEFT, padx=(0, 6))

    self.entry_busqueda = tk.Entry(
        card_busqueda_dat,
        font=("Segoe UI", 11),
        bd=1,
        relief="solid",
        bg="#FAF5FF",
        fg="#334155",
    )
    self.entry_busqueda.pack(
        side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 8), ipady=3
    )
    self.entry_busqueda.bind("<Return>", lambda event_dat: self.buscar_registro())

    btn_buscar_dat = ttk.Button(
        card_busqueda_dat, text="🔍 Buscar", command=self.buscar_registro
    )
    btn_buscar_dat.pack(side=tk.LEFT, padx=(0, 4))

    btn_reset_dat = ttk.Button(
        card_busqueda_dat, text="🌈 Ver Todos", command=self.resetear_tabla
    )
    btn_reset_dat.pack(side=tk.LEFT, padx=(0, 4))

    btn_nuevo_dat = ttk.Button(
        card_busqueda_dat,
        text="➕ Registrar",
        style="Verde.TButton",
        command=self.abrir_ventana_registro,
    )
    btn_nuevo_dat.pack(side=tk.LEFT)

    # --- CONTENEDOR INFERIOR: TABLA (IZQ) Y PESTAÑA LATERAL (DER) ---
    cuerpo_frame_dat = tk.Frame(main_frame_dat, bg="#F3E8FF")
    cuerpo_frame_dat.pack(fill=tk.BOTH, expand=True)

    # 1. Tabla a la izquierda
    card_tabla_dat = tk.Frame(
        cuerpo_frame_dat,
        bg="#FFFFFF",
        highlightbackground="#DDD6FE",
        highlightthickness=2,
        padx=8,
        pady=8,
    )
    card_tabla_dat.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

    columns = ("indice", "dni", "paterno", "materno", "nombre")
    self.tree = ttk.Treeview(
        card_tabla_dat, columns=columns, show="headings", selectmode="browse"
    )

    self.tree.heading("indice", text="Índice / Iteración")
    self.tree.heading("dni", text="DNI")
    self.tree.heading("paterno", text="Ap. Paterno")
    self.tree.heading("materno", text="Ap. Materno")
    self.tree.heading("nombre", text="Nombres")

    self.tree.column("indice", width=100, anchor=tk.CENTER)
    self.tree.column("dni", width=90, anchor=tk.CENTER)
    self.tree.column("paterno", width=120, anchor=tk.W)
    self.tree.column("materno", width=120, anchor=tk.W)
    self.tree.column("nombre", width=150, anchor=tk.W)

    self.tree.bind("<<TreeviewSelect>>", self.mostrar_detalle_seleccion)

    scrollbar_dat = ttk.Scrollbar(
        card_tabla_dat, orient=tk.VERTICAL, command=self.tree.yview
    )
    self.tree.configure(yscrollcommand=scrollbar_dat.set)

    self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    scrollbar_dat.pack(side=tk.RIGHT, fill=tk.Y)

    # 2. Pestaña Lateral Derecha (Detalles y Botón de PDF)
    card_lateral_dat = tk.Frame(
        cuerpo_frame_dat,
        bg="#FEF3C7",
        highlightbackground="#FDE68A",
        highlightthickness=2,
        padx=15,
        pady=15,
        width=280,
    )
    card_lateral_dat.pack(side=tk.RIGHT, fill=tk.Y)
    card_lateral_dat.pack_propagate(False)

    lbl_lateral_titulo_dat = tk.Label(
        card_lateral_dat,
        text="📌 Detalle del Registro",
        bg="#FEF3C7",
        fg="#B45309",
        font=("Segoe UI", 11, "bold"),
    )
    lbl_lateral_titulo_dat.pack(anchor=tk.W, pady=(0, 10))

    self.lbl_info_indice = tk.Label(
        card_lateral_dat,
        text="• Índice: ---",
        bg="#FEF3C7",
        fg="#78350F",
        font=("Segoe UI", 10),
        anchor="w",
    )
    self.lbl_info_indice.pack(anchor=tk.W, pady=4)

    self.lbl_info_dni = tk.Label(
        card_lateral_dat,
        text="• DNI: ---",
        bg="#FEF3C7",
        fg="#78350F",
        font=("Segoe UI", 10),
        anchor="w",
    )
    self.lbl_info_dni.pack(anchor=tk.W, pady=4)

    self.lbl_info_paterno = tk.Label(
        card_lateral_dat,
        text="• Ap. Paterno: ---",
        bg="#FEF3C7",
        fg="#78350F",
        font=("Segoe UI", 10),
        anchor="w",
    )
    self.lbl_info_paterno.pack(anchor=tk.W, pady=4)

    self.lbl_info_materno = tk.Label(
        card_lateral_dat,
        text="• Ap. Materno: ---",
        bg="#FEF3C7",
        fg="#78350F",
        font=("Segoe UI", 10),
        anchor="w",
    )
    self.lbl_info_materno.pack(anchor=tk.W, pady=4)

    self.lbl_info_nombre = tk.Label(
        card_lateral_dat,
        text="• Nombres: ---",
        bg="#FEF3C7",
        fg="#78350F",
        font=("Segoe UI", 10),
        anchor="w",
    )
    self.lbl_info_nombre.pack(anchor=tk.W, pady=4)

    # Botón para generar el reporte PDF nativo
    btn_pdf_dat = ttk.Button(
        card_lateral_dat,
        text="📄 Generar Reporte PDF",
        style="PDF.TButton",
        command=self.generar_reporte_pdf_nativo,
    )
    btn_pdf_dat.pack(side=tk.BOTTOM, fill=tk.X, pady=(15, 0))

    # Barra de estado inferior
    self.lbl_estado = tk.Label(
        main_frame_dat,
        text="💡 Selecciona una persona para ver sus detalles y generar su reporte PDF.",
        bg="#F3E8FF",
        fg="#7C3AED",
        font=("Segoe UI", 9, "italic"),
    )
    self.lbl_estado.pack(anchor=tk.W, pady=(8, 0))

  def generar_reporte_pdf_nativo(self):
    """Genera una ficha elegante en HTML y la abre para imprimir o guardar como PDF"""
    if not self.registro_actual:
      messagebox.showwarning(
          "Aviso",
          "Por favor, selecciona una persona de la lista para generar su"
          " reporte.",
      )
      return

    indice_dat, dni_dat, paterno_dat, materno_dat, nombre_dat = self.registro_actual

    # Contenido HTML con diseño profesional corporativo/pastel
    html_contenido_dat = f"""
        <!DOCTYPE html>
        <html lang="es">
        <head>
            <meta charset="UTF-8">
            <title>Ficha de Identidad - {paterno_dat} {nombre_dat}</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    background-color: #F8FAFC;
                    color: #1E293B;
                    margin: 0;
                    padding: 40px;
                }}
                .card {{
                    background: #FFFFFF;
                    max-width: 600px;
                    margin: 0 auto;
                    padding: 30px;
                    border-radius: 12px;
                    box-shadow: 0 4px 15px rgba(0,0,0,0.08);
                    border-top: 6px solid #8B5CF6;
                }}
                .header {{
                    text-align: center;
                    border-bottom: 2px solid #F1F5F9;
                    padding-bottom: 20px;
                    margin-bottom: 25px;
                }}
                .header h1 {{
                    color: #6D28D9;
                    margin: 0;
                    font-size: 22px;
                }}
                .header p {{
                    color: #64748B;
                    font-size: 13px;
                    margin: 5px 0 0 0;
                }}
                .info-table {{
                    width: 100%;
                    border-collapse: collapse;
                    margin-bottom: 30px;
                }}
                .info-table th, .info-table td {{
                    padding: 12px 15px;
                    text-align: left;
                    border-bottom: 1px solid #E2E8F0;
                }}
                .info-table th {{
                    background-color: #F3E8FF;
                    color: #5B21B6;
                    width: 35%;
                    font-size: 14px;
                }}
                .info-table td {{
                    color: #334155;
                    font-size: 14px;
                    font-weight: 500;
                }}
                .footer {{
                    text-align: center;
                    color: #94A3B8;
                    font-size: 12px;
                    border-top: 1px solid #F1F5F9;
                    padding-top: 15px;
                }}
                .btn-print {{
                    display: block;
                    width: 100%;
                    background-color: #8B5CF6;
                    color: white;
                    border: none;
                    padding: 12px;
                    font-size: 15px;
                    font-weight: bold;
                    border-radius: 6px;
                    cursor: pointer;
                    text-align: center;
                    text-decoration: none;
                }}
                .btn-print:hover {{
                    background-color: #7C3AED;
                }}
                @media print {{
                    .btn-print {{ display: none; }}
                    body {{ background-color: #FFFFFF; padding: 0; }}
                    .card {{ box-shadow: none; border: none; }}
                }}
            </style>
        </head>
        <body>
            <div class="card">
                <div class="header">
                    <h1>Ficha Individual de Identidad</h1>
                    <p>Sistema de Gestión de Registros</p>
                </div>
                
                <table class="info-table">
                    <tr>
                        <th>Índice / Iteración</th>
                        <td>{indice_dat}</td>
                    </tr>
                    <tr>
                        <th>Número de DNI</th>
                        <td>{dni_dat}</td>
                    </tr>
                    <tr>
                        <th>Apellido Paterno</th>
                        <td>{paterno_dat}</td>
                    </tr>
                    <tr>
                        <th>Apellido Materno</th>
                        <td>{materno_dat}</td>
                    </tr>
                    <tr>
                        <th>Nombres Completos</th>
                        <td>{nombre_dat}</td>
                    </tr>
                </table>

                <button class="btn-print" onclick="window.print()">🖨️ Guardar como PDF / Imprimir Ficha</button>

                <div class="footer" style="margin-top: 20px;">
                    Documento generado automáticamente desde la aplicación de escritorio.
                </div>
            </div>
        </body>
        </html>
        """

    try:
      # Crear un archivo HTML temporal
      fd_dat, ruta_html_dat = tempfile.mkstemp(suffix=".html")
      with os.fdopen(fd_dat, "w", encoding="utf-8") as f_dat:
        f_dat.write(html_contenido_dat)

      # Abrir en el navegador predeterminado del usuario
      webbrowser.open("file://" + os.path.abspath(ruta_html_dat))

      messagebox.showinfo(
          "Reporte Abierto 📄",
          "Se ha abierto la ficha en tu navegador.\n\nPara guardarla como PDF,"
          " presiona Ctrl + P y selecciona 'Guardar como PDF'.",
      )
    except Exception as e:
      messagebox.showerror(
          "Error", f"No se pudo abrir el reporte en el navegador:\n{e}"
      )

  def abrir_ventana_registro(self):
    ventana_reg_dat = tk.Toplevel(self.root)
    ventana_reg_dat.title("Registrar Nueva Persona")
    ventana_reg_dat.geometry("360x310")
    ventana_reg_dat.config(bg="#F3E8FF")
    ventana_reg_dat.grab_set()

    lbl_head_dat = tk.Label(
        ventana_reg_dat,
        text="📝 Ingrese los datos:",
        bg="#F3E8FF",
        fg="#6D28D9",
        font=("Segoe UI", 11, "bold"),
    )
    lbl_head_dat.pack(pady=10)

    tk.Label(
        ventana_reg_dat,
        text="DNI (8 dígitos):",
        bg="#F3E8FF",
        fg="#4C1D95",
        font=("Segoe UI", 9, "bold"),
    ).pack(anchor="w", padx=25)
    entry_dni_dat = tk.Entry(ventana_reg_dat, font=("Segoe UI", 10), width=32)
    entry_dni_dat.pack(padx=25, pady=2)

    tk.Label(
        ventana_reg_dat,
        text="Apellido Paterno:",
        bg="#F3E8FF",
        fg="#4C1D95",
        font=("Segoe UI", 9, "bold"),
    ).pack(anchor="w", padx=25)
    entry_pat_dat = tk.Entry(ventana_reg_dat, font=("Segoe UI", 10), width=32)
    entry_pat_dat.pack(padx=25, pady=2)

    tk.Label(
        ventana_reg_dat,
        text="Apellido Materno:",
        bg="#F3E8FF",
        fg="#4C1D95",
        font=("Segoe UI", 9, "bold"),
    ).pack(anchor="w", padx=25)
    entry_mat_dat = tk.Entry(ventana_reg_dat, font=("Segoe UI", 10), width=32)
    entry_mat_dat.pack(padx=25, pady=2)

    tk.Label(
        ventana_reg_dat,
        text="Nombres:",
        bg="#F3E8FF",
        fg="#4C1D95",
        font=("Segoe UI", 9, "bold"),
    ).pack(anchor="w", padx=25)
    entry_nom_dat = tk.Entry(ventana_reg_dat, font=("Segoe UI", 10), width=32)
    entry_nom_dat.pack(padx=25, pady=2)

    def guardar_registro():
      d_dat = entry_dni_dat.get().strip()
      p_dat = entry_pat_dat.get().strip()
      m_dat = entry_mat_dat.get().strip()
      n_dat = entry_nom_dat.get().strip()

      if not d_dat or not p_dat or not m_dat or not n_dat:
        messagebox.showerror(
            "Error", "Todos los campos son obligatorios.", parent=ventana_reg_dat
        )
        return

      if not d_dat.isdigit() or len(d_dat) != 8:
        messagebox.showerror(
            "Error",
            "El DNI debe contener exactamente 8 números.",
            parent=ventana_reg_dat,
        )
        return

      self.registros.append(
          {"dni": d_dat, "paterno": p_dat, "materno": m_dat, "nombre": n_dat}
      )
      self.cargar_tabla(self.registros)
      messagebox.showinfo(
          "Éxito", "Persona registrada correctamente.", parent=ventana_reg_dat
      )
      ventana_reg_dat.destroy()

    btn_guardar_dat = tk.Button(
        ventana_reg_dat,
        text="Guardar Registro",
        bg="#8B5CF6",
        fg="white",
        font=("Segoe UI", 10, "bold"),
        command=guardar_registro,
        relief="flat",
        padx=10,
        pady=5,
    )
    btn_guardar_dat.pack(pady=15)

  def cargar_tabla(self, lista_registros_dat):
    for item_dat in self.tree.get_children():
      self.tree.delete(item_dat)

    # Ordenar alfabéticamente por Apellido Paterno (A-Z)
    registros_ordenados_dat = sorted(
        lista_registros_dat, key=lambda r_dat: self.limpiar_acentos(r_dat["paterno"])
    )

    for idx_dat, reg_dat in enumerate(registros_ordenados_dat, start=1):
      self.tree.insert(
          "",
          tk.END,
          values=(
              f"#{idx_dat}",
              reg_dat["dni"],
              reg_dat["paterno"],
              reg_dat["materno"],
              reg_dat["nombre"],
          ),
      )

    items_dat = self.tree.get_children()
    if items_dat:
      self.tree.selection_set(items_dat[0])
      self.mostrar_detalle_seleccion(None)
    else:
      self.registro_actual = None

    self.lbl_estado.config(
        text=(
            f"✨ Total de registros: {len(self.registros)} (Ordenados"
            " alfabéticamente A-Z)."
        )
    )

  def mostrar_detalle_seleccion(self, event_dat):
    seleccion_dat = self.tree.selection()
    if seleccion_dat:
      item_dat = self.tree.item(seleccion_dat)
      valores_dat = item_dat["values"]
      if valores_dat:
        self.registro_actual = valores_dat
        self.lbl_info_indice.config(text=f"• Índice: {valores_dat[0]}")
        self.lbl_info_dni.config(text=f"• DNI: {valores_dat[1]}")
        self.lbl_info_paterno.config(text=f"• Ap. Paterno: {valores_dat[2]}")
        self.lbl_info_materno.config(text=f"• Ap. Materno: {valores_dat[3]}")
        self.lbl_info_nombre.config(text=f"• Nombres: {valores_dat[4]}")

  def buscar_registro(self):
    criterio_dat = self.entry_busqueda.get().strip()
    if not criterio_dat:
      messagebox.showwarning(
          "Aviso", "Por favor, escribe un apellido paterno para buscar."
      )
      return

    criterio_limpio_dat = self.limpiar_acentos(criterio_dat)
    resultados_dat = [
        reg_dat
        for reg_dat in self.registros
        if criterio_limpio_dat in self.limpiar_acentos(reg_dat["paterno"])
    ]

    if resultados_dat:
      self.cargar_tabla(resultados_dat)
    else:
      messagebox.showinfo(
          "Sin Resultados",
          f"No se encontró ningún registro con el apellido '{criterio_dat}'.",
      )
      self.cargar_tabla([])

  def resetear_tabla(self):
    self.entry_busqueda.delete(0, tk.END)
    self.cargar_tabla(self.registros)


if __name__ == "__main__":
  root_dat = tk.Tk()
  app_dat = AppPastelDNI(root_dat)
  root_dat.mainloop()
