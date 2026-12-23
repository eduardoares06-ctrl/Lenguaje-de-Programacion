import random
import tkinter as tk
from tkinter import filedialog, messagebox
from fpdf import FPDF
import openpyxl

# Lista global para almacenar los registros activos (hasta 10)
registros_dat = []
ultimo_resultado_texto_dat = ""
ultimo_apellido_buscado_dat = ""


# --- DIBUJO Y ANIMACIÓN DE SNOOPY EN CANVAS NATIVO ---
class SnoopyAnimado(tk.Canvas):

  def __init__(self, master_dat, **kwargs_dat):
    super().__init__(
        master_dat, width=120, height=110, highlightthickness=0, **kwargs_dat
    )
    self.oreja_arriba = False
    self.dibujar_snoopy()
    self.animar()

  def dibujar_snoopy(self):
    self.delete("all")
    # Sombra suave pastel
    self.create_oval(25, 92, 95, 104, fill="#F8C8DC", outline="")

    # Cuerpo / Cuello y collar rojo
    self.create_oval(45, 72, 75, 96, fill="#FFFFFF", outline="#222222", width=2)
    self.create_rectangle(
        47, 73, 73, 79, fill="#E63946", outline="#222222", width=1.5
    )

    # Cabeza (hocico y cráneo)
    self.create_oval(24, 34, 72, 68, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(46, 20, 88, 66, fill="#FFFFFF", outline="#222222", width=2)
    self.create_oval(32, 36, 78, 65, fill="#FFFFFF", outline="")

    # Nariz negra brillante
    self.create_oval(20, 42, 31, 51, fill="#222222", outline="#222222")
    self.create_oval(22, 44, 25, 46, fill="#FFFFFF", outline="")

    # Sonrisa tierna
    self.create_arc(
        30, 45, 58, 62, start=200, extent=130, style=tk.ARC, width=2
    )

    # Ojito
    self.create_oval(52, 35, 56, 42, fill="#222222", outline="")

    # Oreja animada
    if self.oreja_arriba:
      self.create_oval(
          68, 32, 96, 62, fill="#222222", outline="#222222", width=2
      )
      self.create_text(
          98, 22, text="<3", fill="#FF69B4", font=("Segoe UI", 10, "bold")
      )
    else:
      self.create_oval(
          66, 38, 86, 76, fill="#222222", outline="#222222", width=2
      )

  def animar(self):
    self.oreja_arriba = not self.oreja_arriba
    self.dibujar_snoopy()
    self.after(650, self.animar)


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_por_apellido_paterno(lista_registros_dat, apellido_buscar_dat):
  resultados_texto_dat = ""
  encontrado_dat = 0
  n_dat = len(lista_registros_dat)

  resultados_texto_dat += f"{'iteracion':<12} {'i':<6} {'Apellido Paterno':<18}\n"
  resultados_texto_dat += (
      "------------------------------------------------------------\n"
  )

  for i_dat in range(n_dat):
    iteracion_dat = i_dat + 1
    reg_dat = lista_registros_dat[i_dat]
    paterno_actual_dat = reg_dat["paterno"]

    coincide_dat = paterno_actual_dat.strip().lower() == apellido_buscar_dat.strip().lower()

    if coincide_dat:
      resultados_texto_dat += (
          f"{iteracion_dat:<12} {i_dat:<6} {paterno_actual_dat:<18}    Si\n"
      )
      resultados_texto_dat += "\nElemento encontrado:\n"
      resultados_texto_dat += f"indice: {i_dat}\n"
      resultados_texto_dat += f"iteracion: {iteracion_dat}\n"
      resultados_texto_dat += (
          f"contenido: DNI: {reg_dat['dni']} | Apellidos y Nombres: {reg_dat['paterno']}"
          f" {reg_dat['materno']}, {reg_dat['nombre']}\n"
      )
      encontrado_dat = 1
      break
    else:
      resultados_texto_dat += (
          f"{iteracion_dat:<12} {i_dat:<6} {paterno_actual_dat:<18}    No\n"
      )

  if encontrado_dat == 0:
    resultados_texto_dat += (
        f"\nEl apellido paterno '{apellido_buscar_dat}' no se encuentra en los"
        " registros.\n"
    )

  return resultados_texto_dat


# --- CARGAR EXCEL Y EXTRAER 10 ALEATORIOS ---
def cargar_desde_excel():
  animar_boton(btn_excel_dat, "#E6E6FA", "#FFB6C1")
  ruta_archivo_dat = filedialog.askopenfilename(
      title="Seleccionar archivo Excel",
      filetypes=[("Archivos Excel", "*.xlsx")],
  )
  if not ruta_archivo_dat:
    return

  try:
    wb_dat = openpyxl.load_workbook(ruta_archivo_dat, data_only=True)
    hoja_dat = wb_dat.active
    todos_los_datos_dat = []

    for idx_dat, fila_dat in enumerate(hoja_dat.iter_rows(values_only=True)):
      if not fila_dat or len(fila_dat) < 4:
        continue
      if idx_dat == 0 and str(fila_dat[0]).strip().lower() in ["dni", "codigo", "id"]:
        continue

      dni_dat = str(fila_dat[0]).strip() if fila_dat[0] is not None else ""
      paterno_dat = str(fila_dat[1]).strip() if fila_dat[1] is not None else ""
      materno_dat = str(fila_dat[2]).strip() if fila_dat[2] is not None else ""
      nombre_dat = str(fila_dat[3]).strip() if fila_dat[3] is not None else ""

      if dni_dat and paterno_dat and nombre_dat:
        todos_los_datos_dat.append((dni_dat, paterno_dat, materno_dat, nombre_dat))

    if not todos_los_datos_dat:
      messagebox.showerror(
          "Error",
          "No se encontraron filas validas (Columnas: DNI, Paterno, Materno,"
          " Nombre).",
      )
      return

    cantidad_muestra_dat = min(10, len(todos_los_datos_dat))
    seleccionados_dat = random.sample(todos_los_datos_dat, cantidad_muestra_dat)

    for i_dat in range(10):
      entradas_dni_dat[i_dat].delete(0, tk.END)
      entradas_paterno_dat[i_dat].delete(0, tk.END)
      entradas_materno_dat[i_dat].delete(0, tk.END)
      entradas_nombre_dat[i_dat].delete(0, tk.END)

      if i_dat < len(seleccionados_dat):
        entradas_dni_dat[i_dat].insert(0, seleccionados_dat[i_dat][0])
        entradas_paterno_dat[i_dat].insert(0, seleccionados_dat[i_dat][1])
        entradas_materno_dat[i_dat].insert(0, seleccionados_dat[i_dat][2])
        entradas_nombre_dat[i_dat].insert(0, seleccionados_dat[i_dat][3])

    guardar_registros(silencioso=True)
    messagebox.showinfo(
        "Excel Cargado",
        f"Se leyeron {len(todos_los_datos_dat)} registros y se seleccionaron"
        f" {cantidad_muestra_dat} aleatorios.",
    )
  except Exception as e:
    messagebox.showerror("Error al leer Excel", f"Detalle: {e}")


# --- EXPORTAR RESULTADO DE BÚSQUEDA A PDF ---
def descargar_pdf():
  animar_boton(btn_pdf, "#FFD1DC", "#D8BFD8")
  if not ultimo_resultado_texto_dat:
    messagebox.showwarning(
        "Sin datos", "Primero realice una busqueda para poder descargar el PDF."
    )
    return

  ruta_guardado_dat = filedialog.asksaveasfilename(
      defaultextension=".pdf",
      filetypes=[("Archivo PDF", "*.pdf")],
      initialfile=f"Busqueda_{ultimo_apellido_buscado_dat}.pdf",
      title="Guardar reporte en PDF",
  )
  if not ruta_guardado_dat:
    return

  try:
    pdf_dat = FPDF()
    pdf_dat.add_page()

    pdf_dat.set_fill_color(255, 228, 225)
    pdf_dat.set_text_color(138, 43, 226)
    pdf_dat.set_font("Arial", "B", 15)
    pdf_dat.cell(
        0,
        12,
        "Reporte de Busqueda Secuencial",
        ln=True,
        align="C",
        fill=True,
    )
    pdf_dat.ln(6)

    pdf_dat.set_text_color(40, 40, 40)
    pdf_dat.set_font("Courier", size=10)

    for linea_dat in ultimo_resultado_texto_dat.split("\n"):
      linea_segura_dat = linea_dat.encode("latin-1", "replace").decode("latin-1")
      pdf_dat.cell(0, 6, linea_segura_dat, ln=True)

    pdf_dat.output(ruta_guardado_dat)
    messagebox.showinfo(
        "PDF Guardado", "El reporte PDF se descargo correctamente."
    )
  except Exception as e:
    messagebox.showerror("Error", f"No se pudo generar el PDF: {e}")


# --- ANIMACIONES DE INTERFAZ ---
def animar_boton(btn_dat, color_original_dat, color_animacion_dat):
  btn_dat.config(bg=color_animacion_dat)
  root_dat.after(120, lambda: btn_dat.config(bg="#FFFFFF"))
  root_dat.after(240, lambda: btn_dat.config(bg=color_original_dat))


def mostrar_texto_animado(texto_completo_dat, index_dat=0):
  if index_dat == 0:
    txt_resultado.config(state=tk.NORMAL)
    txt_resultado.delete("1.0", tk.END)

  if index_dat < len(texto_completo_dat):
    txt_resultado.insert(tk.END, texto_completo_dat[index_dat])
    txt_resultado.see(tk.END)
    root_dat.after(4, lambda: mostrar_texto_animado(texto_completo_dat, index_dat + 1))
  else:
    txt_resultado.config(state=tk.DISABLED)


# --- GUARDAR Y BUSCAR ---
def guardar_registros(silencioso=False):
  global registros_dat
  registros_dat = []
  if not silencioso:
    animar_boton(btn_guardar, "#D8BFD8", "#FFB6C1")

  for i_dat in range(10):
    dni_dat = entradas_dni_dat[i_dat].get().strip()
    paterno_dat = entradas_paterno_dat[i_dat].get().strip()
    materno_dat = entradas_materno_dat[i_dat].get().strip()
    nombre_dat = entradas_nombre_dat[i_dat].get().strip()

    if dni_dat and paterno_dat and nombre_dat:
      registros_dat.append({
          "dni": dni_dat,
          "paterno": paterno_dat,
          "materno": materno_dat,
          "nombre": nombre_dat,
      })

  if not registros_dat:
    if not silencioso:
      messagebox.showerror("Error", "Debe ingresar al menos un registro valido.")
    return

  if not silencioso:
    messagebox.showinfo(
        "Exito", f"Se guardaron {len(registros_dat)} registros activos."
    )


def ejecutar_busqueda():
  global ultimo_resultado_texto_dat, ultimo_apellido_buscado_dat
  animar_boton(btn_ejecutar, "#D8BFD8", "#FFB6C1")

  if not registros_dat:
    guardar_registros(silencioso=True)
    if not registros_dat:
      messagebox.showwarning(
          "Advertencia", "Cargue un Excel o ingrese datos primero."
      )
      return

  apellido_buscar_dat = entrada_buscar.get().strip()
  if not apellido_buscar_dat:
    messagebox.showerror("Error", "Ingrese un apellido paterno para buscar.")
    return

  texto_inicial_dat = (
      f"Registros activos en memoria: {len(registros_dat)} elementos\n"
      f"Buscar Apellido Paterno: {apellido_buscar_dat}\n\n"
  )
  salida_tabla_dat = buscar_por_apellido_paterno(registros_dat, apellido_buscar_dat)

  ultimo_apellido_buscado_dat = apellido_buscar_dat
  ultimo_resultado_texto_dat = texto_inicial_dat + salida_tabla_dat

  mostrar_texto_animado(ultimo_resultado_texto_dat)


# --- CONFIGURACIÓN DE LA VENTANA PRINCIPAL ---
root_dat = tk.Tk()
root_dat.title("Busqueda Secuencial - Snoopy & Excel")
root_dat.geometry("780x880")
root_dat.config(bg="#FFF0F5")

frame_header_dat = tk.Frame(root_dat, bg="#FFE4E1", bd=2, relief="groove")
frame_header_dat.pack(pady=10, fill="x", padx=15)

snoopy_dat = SnoopyAnimado(frame_header_dat, bg="#FFE4E1")
snoopy_dat.pack(side=tk.LEFT, padx=15)

frame_titulos_dat = tk.Frame(frame_header_dat, bg="#FFE4E1")
frame_titulos_dat.pack(side=tk.LEFT, expand=True, fill="both", pady=10)

lbl_titulo_dat = tk.Label(
    frame_titulos_dat,
    text="Busqueda Secuencial Interactiva",
    font=("Segoe UI", 16, "bold"),
    bg="#FFE4E1",
    fg="#8A2BE2",
)
lbl_titulo_dat.pack(anchor="w")

lbl_subtitulo_dat = tk.Label(
    frame_titulos_dat,
    text="Importacion aleatoria desde Excel (10 registros) y reporte PDF",
    font=("Segoe UI", 9, "italic"),
    bg="#FFE4E1",
    fg="#6A5ACD",
)
lbl_subtitulo_dat.pack(anchor="w", pady=2)

btn_excel_dat = tk.Button(
    frame_titulos_dat,
    text="Adjuntar Excel (.xlsx) - 10 Aleatorios",
    command=cargar_desde_excel,
    bg="#E6E6FA",
    fg="#4B0082",
    font=("Segoe UI", 9, "bold"),
    padx=10,
    pady=4,
    relief="raised",
)
btn_excel_dat.pack(anchor="w", pady=6)

frame_form_dat = tk.LabelFrame(
    root_dat,
    text=" Muestra Activa (10 Registros) ",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10, "bold"),
    padx=12,
    pady=8,
)
frame_form_dat.pack(pady=4, padx=15, fill="x")

tk.Label(
    frame_form_dat, text="DNI", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=1, padx=5)
tk.Label(
    frame_form_dat, text="A. Paterno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=2, padx=5)
tk.Label(
    frame_form_dat, text="A. Materno", bg="#FFE4E1", font=("Segoe UI", 9, "bold")
).grid(row=0, column=3, padx=5)
tk.Label(
    frame_form_dat,
    text="Nombres",
    bg="#FFE4E1",
    font=("Segoe UI", 9, "bold"),
).grid(row=0, column=4, padx=5)

entradas_dni_dat = []
entradas_paterno_dat = []
entradas_materno_dat = []
entradas_nombre_dat = []

ejemplos_iniciales_dat = [
    ("45123456", "Churata", "Yucra", "Licia D' Aline"),
    ("78451236", "Mamani", "Roque", "Reynaldo"),
    ("12345678", "Condori", "Vilca", "Jorge Luis"),
    ("98765432", "Perez", "Gomez", "Ana Maria"),
    ("45678912", "Quispe", "Flores", "Carlos Alberto"),
]

for i_dat in range(10):
  tk.Label(
      frame_form_dat, text=f"[{i_dat}]", bg="#FFE4E1", font=("Segoe UI", 8, "bold")
  ).grid(row=i_dat + 1, column=0, sticky="w", pady=2)

  e_dni_dat = tk.Entry(frame_form_dat, width=11, font=("Segoe UI", 9))
  e_dni_dat.grid(row=i_dat + 1, column=1, padx=5, pady=2)
  entradas_dni_dat.append(e_dni_dat)

  e_pat_dat = tk.Entry(frame_form_dat, width=14, font=("Segoe UI", 9))
  e_pat_dat.grid(row=i_dat + 1, column=2, padx=5, pady=2)
  entradas_paterno_dat.append(e_pat_dat)

  e_mat_dat = tk.Entry(frame_form_dat, width=14, font=("Segoe UI", 9))
  e_mat_dat