import tkinter as tk
from tkinter import messagebox


# --- FUNCIÓN LÓGICA DE BÚSQUEDA SECUENCIAL ---
def buscar_secuencial(arreglo_dat, buscar_dat):
  resultados_texto_dat = ""
  encontrado_dat = 0
  n_dat = len(arreglo_dat)

  # Cabecera y línea divisoria exacta
  resultados_texto_dat += f"{'iteracion':<12} {'i':<6} {'arreglo[i]'}\n"
  resultados_texto_dat += "--------------------------------------------------\n"

  for i_dat in range(n_dat):
    iteracion_dat = i_dat + 1

    if arreglo_dat[i_dat] == buscar_dat:
      resultados_texto_dat += (
          f"{iteracion_dat:<12} {i_dat:<6} {arreglo_dat[i_dat]:<12}    Si\n"
      )
      resultados_texto_dat += "\nElemento encontrado:\n"
      resultados_texto_dat += f"indice: {i_dat}\n"
      resultados_texto_dat += f"iteracion: {iteracion_dat}\n"
      resultados_texto_dat += f"contenido: {arreglo_dat[i_dat]}\n"
      encontrado_dat = 1
      break
    else:
      resultados_texto_dat += (
          f"{iteracion_dat:<12} {i_dat:<6} {arreglo_dat[i_dat]:<12}    No\n"
      )

  if encontrado_dat == 0:
    resultados_texto_dat += (
        f"\nEl numero {buscar_dat} no se encuentra en el arreglo.\n"
    )

  return resultados_texto_dat


# --- FUNCIÓN DE CONTROL DE LA INTERFAZ ---
def ejecutar():
  try:
    texto_arreglo_dat = entrada_arreglo_dat.get()
    if "," in texto_arreglo_dat:
      arreglo_dat = [int(x_dat.strip()) for x_dat in texto_arreglo_dat.split(",") if x_dat.strip()]
    else:
      arreglo_dat = [int(x_dat) for x_dat in texto_arreglo_dat.split() if x_dat.strip()]

    if not arreglo_dat:
      messagebox.showerror("Error", "El arreglo no puede estar vacio.")
      return

    buscar_dat = int(entrada_buscar_dat.get())
  except ValueError:
    messagebox.showerror(
        "Error", "Por favor, ingrese unicamente numeros enteros validos."
    )
    return

  txt_resultado_dat.config(state=tk.NORMAL)
  txt_resultado_dat.delete("1.0", tk.END)

  txt_resultado_dat.insert(tk.END, f"Arreglo ingresado: {arreglo_dat}\n")
  txt_resultado_dat.insert(tk.END, f"Buscar: {buscar_dat}\n\n")

  salida_tabla_dat = buscar_secuencial(arreglo_dat, buscar_dat)
  txt_resultado_dat.insert(tk.END, salida_tabla_dat)

  txt_resultado_dat.config(state=tk.DISABLED)


# --- CONFIGURACIÓN DE LA VENTANA (Estética Pastel Femenina) ---
root_dat = tk.Tk()
root_dat.title("Busqueda Secuencial - Prueba de Escritorio")
root_dat.geometry("580x620")
root_dat.config(bg="#FFF0F5")  # Fondo rosa pastel muy suave

# Título principal
lbl_titulo_dat = tk.Label(
    root_dat,
    text="Busqueda Secuencial",
    font=("Segoe UI", 16, "bold"),
    bg="#FFF0F5",
    fg="#8A2BE2",  # Lila elegante
)
lbl_titulo_dat.pack(pady=12)

# Contenedor de entradas
frame_inputs_dat = tk.Frame(
    root_dat, bg="#FFE4E1", padx=15, pady=15, relief="groove", bd=2
)
frame_inputs_dat.pack(pady=5, padx=20, fill="x")

lbl_arreglo_dat = tk.Label(
    frame_inputs_dat,
    text="Elementos del arreglo (ej: 64, 25, 12, 22, 11):",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
lbl_arreglo_dat.grid(row=0, column=0, sticky="w", pady=3)

entrada_arreglo_dat = tk.Entry(
    frame_inputs_dat, width=32, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
entrada_arreglo_dat.grid(row=1, column=0, pady=5, sticky="w")
entrada_arreglo_dat.insert(0, "64, 25, 12, 22, 11")

lbl_buscar_dat = tk.Label(
    frame_inputs_dat,
    text="Numero que va a buscar:",
    bg="#FFE4E1",
    fg="#4A4A4A",
    font=("Segoe UI", 10),
)
lbl_buscar_dat.grid(row=2, column=0, sticky="w", pady=(8, 3))

entrada_buscar_dat = tk.Entry(
    frame_inputs_dat, width=12, font=("Segoe UI", 10), bg="#FFFFFF", fg="#333333"
)
entrada_buscar_dat.grid(row=3, column=0, sticky="w", pady=5)
entrada_buscar_dat.insert(0, "22")

# Botón estilizado
btn_ejecutar_dat = tk.Button(
    root_dat,
    text="Ejecutar Busqueda",
    command=ejecutar,
    bg="#D8BFD8",  # Lila pastel
    fg="#4B0082",
    font=("Segoe UI", 11, "bold"),
    activebackground="#FFB6C1",
    relief="raised",
    padx=12,
    pady=6,
)
btn_ejecutar_dat.pack(pady=12)

# Cuadro de resultados
txt_resultado_dat = tk.Text(
    root_dat,
    height=18,
    width=65,
    font=("Consolas", 10),
    bg="#FFFFFF",
    fg="#333333",
    state=tk.DISABLED,
)
txt_resultado_dat.pack(pady=10, padx=20)

root_dat.mainloop()
