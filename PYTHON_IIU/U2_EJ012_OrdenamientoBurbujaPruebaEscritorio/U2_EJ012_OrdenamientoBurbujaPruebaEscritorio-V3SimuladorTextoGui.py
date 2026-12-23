import tkinter as tk
from tkinter import messagebox, scrolledtext

def mostrar_array(arr_dat):
    return "[" + ", ".join(map(str, arr_dat)) + "]"

def ejecutar_burbuja(arr_original_dat, texto_salida_dat):
    arr_dat = list(arr_original_dat)
    n_dat = len(arr_dat)
    
    texto_salida_dat.insert(tk.END, f"Números almacenados en un array = {mostrar_array(arr_dat)}\n\n")
    texto_salida_dat.insert(tk.END, "Prueba de escritorio\n\n")
    
    indices_str_dat = ", ".join([f"números [{i_dat}] = {arr_dat[i_dat]}" for i_dat in range(n_dat)])
    texto_salida_dat.insert(tk.END, f"Índices : {indices_str_dat}\n\n")
    
    for i_dat in range(n_dat - 1):
        texto_salida_dat.insert(tk.END, f"Pasada {i_dat + 1} (i = {i_dat}), j varía de 0 a {n_dat - 2 - i_dat}:\n\n")
        
        for j_dat in range(n_dat - 1 - i_dat):
            texto_salida_dat.insert(tk.END, f"  j = {j_dat}: {arr_dat[j_dat]} > {arr_dat[j_dat + 1]}? ")
            if arr_dat[j_dat] > arr_dat[j_dat + 1]:
                texto_salida_dat.insert(tk.END, "Sí. Intercambio -> ")
                arr_dat[j_dat], arr_dat[j_dat + 1] = arr_dat[j_dat + 1], arr_dat[j_dat]
                texto_salida_dat.insert(tk.END, f"{mostrar_array(arr_dat)}\n\n")
            else:
                texto_salida_dat.insert(tk.END, "No.\n\n")
                
        texto_salida_dat.insert(tk.END, f"Resultado: {mostrar_array(arr_dat)}\n\n")
        
    texto_salida_dat.insert(tk.END, f"Resultado final: {mostrar_array(arr_dat)}\n")

def iniciar_ordenamiento(entry_numeros_dat, texto_salida_dat):
    texto_salida_dat.delete(1.0, tk.END)
    entrada_dat = entry_numeros_dat.get().strip()
    if not entrada_dat:
        arr_dat = [64, 25, 12, 22, 11]
    else:
        try:
            arr_dat = [int(x_dat.strip()) for x_dat in entrada_dat.split(",")]
        except ValueError:
            messagebox.showerror("Error", "Por favor, ingresa solo números enteros separados por comas.")
            return
            
    ejecutar_burbuja(arr_dat, texto_salida_dat)

def crear_interfaz():
    ventana_dat = tk.Tk()
    ventana_dat.title("Simulador de Ordenamiento Burbuja")
    ventana_dat.geometry("750x600")  # Corregido de comas a 'x'
    
    # Paleta de colores femenina y delicada (tonos pasteles, rosados y cremas)
    CTE_COLOR_FONDO = "#fdf6f9"
    CTE_COLOR_CONTENEDOR = "#ffffff"
    CTE_COLOR_BOTON = "#e8a4a4"
    CTE_COLOR_BOTON_HOVER = "#f4c2c2"
    CTE_COLOR_TEXTO = "#4a3b4c"
    
    ventana_dat.config(bg=CTE_COLOR_FONDO)
    
    # Título principal
    titulo_dat = tk.Label(ventana_dat, text="Ordenamiento Burbuja - Prueba de Escritorio", 
                      font=("Helvetica", 13, "bold"), bg=CTE_COLOR_FONDO, fg=CTE_COLOR_TEXTO)
    titulo_dat.pack(pady=15)
    
    # Contenedor de entrada
    frame_input_dat = tk.Frame(ventana_dat, bg=CTE_COLOR_FONDO)
    frame_input_dat.pack(pady=5)
    
    lbl_inst_dat = tk.Label(frame_input_dat, text="Ingresa los números separados por comas:", 
                        font=("Helvetica", 10), bg=CTE_COLOR_FONDO, fg=CTE_COLOR_TEXTO)
    lbl_inst_dat.pack(anchor="w", pady=2)
    
    entry_numeros_dat = tk.Entry(frame_input_dat, font=("Helvetica", 11), width=45, bd=2, relief="groove")
    entry_numeros_dat.insert(0, "64, 25, 12, 22, 11")
    entry_numeros_dat.pack(side=tk.LEFT, padx=5, pady=5)
    
    btn_ordenar_dat = tk.Button(frame_input_dat, text="Simular", font=("Helvetica", 10, "bold"),
                            bg=CTE_COLOR_BOTON, fg="white", activebackground=CTE_COLOR_BOTON_HOVER,
                            relief="raised", bd=2, padx=10, pady=2,
                            command=lambda: iniciar_ordenamiento(entry_numeros_dat, area_texto_dat))
    btn_ordenar_dat.pack(side=tk.LEFT, padx=5, pady=5)
    
    # Área de texto desplazable para mostrar el paso a paso
    frame_texto_dat = tk.Frame(ventana_dat, bg=CTE_COLOR_CONTENEDOR, bd=2, relief="groove")
    frame_texto_dat.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
    
    area_texto_dat = scrolledtext.ScrolledText(frame_texto_dat, wrap=tk.WORD, font=("Consolas", 10), 
                                         bg="#fffefd", fg="#3a2e3b", bd=0)
    area_texto_dat.pack(fill=tk.BOTH, expand=True, padx=8, pady=8)
    
    ventana_dat.mainloop()

if __name__ == "__main__":
    crear_interfaz()
