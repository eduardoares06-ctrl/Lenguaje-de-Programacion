import tkinter as tk
from tkinter import messagebox

def mostrar_tabla():
    # Obtener el número ingresado
    entrada_dat = campo_numero_dat.get().strip()
    
    # Validar que sea un entero
    try:
        n_dat = int(entrada_dat)
    except ValueError:
        messagebox.showerror("Error", "Debes ingresar un número entero válido.")
        return
    
    # Limpiar el área de resultados
    texto_resultado_dat.config(state="normal")
    texto_resultado_dat.delete("1.0", tk.END)
    
    # Generar la tabla
    texto_resultado_dat.insert(tk.END, f"Tabla de multiplicar del {n_dat}:\n")
    texto_resultado_dat.insert(tk.END, "-" * 25 + "\n")
    for i_dat in range(1, 11):
        texto_resultado_dat.insert(tk.END, f"{n_dat} x {i_dat:2} = {n_dat * i_dat}\n")
    
    texto_resultado_dat.config(state="disabled")

def limpiar():
    campo_numero_dat.delete(0, tk.END)
    texto_resultado_dat.config(state="normal")
    texto_resultado_dat.delete("1.0", tk.END)
    texto_resultado_dat.config(state="disabled")
    campo_numero_dat.focus()

# --- Ventana principal ---
ventana_dat = tk.Tk()
ventana_dat.title("Tabla de Multiplicar")
ventana_dat.geometry("400x450")
ventana_dat.resizable(False, False)

# --- Título ---
titulo_dat = tk.Label(ventana_dat, text="Tabla de Multiplicar", 
                  font=("Arial", 16, "bold"))
titulo_dat.pack(pady=10)

# --- Marco para entrada ---
marco_entrada_dat = tk.Frame(ventana_dat)
marco_entrada_dat.pack(pady=5)

tk.Label(marco_entrada_dat, text="Número entero:", font=("Arial", 11)).pack(side=tk.LEFT, padx=5)

campo_numero_dat = tk.Entry(marco_entrada_dat, font=("Arial", 12), width=10, justify="center")
campo_numero_dat.pack(side=tk.LEFT, padx=5)
campo_numero_dat.focus()

# Permitir presionar Enter para calcular
campo_numero_dat.bind("<Return>", lambda event_dat: mostrar_tabla())

# --- Botones ---
marco_botones_dat = tk.Frame(ventana_dat)
marco_botones_dat.pack(pady=10)

btn_calcular_dat = tk.Button(marco_botones_dat, text="Mostrar tabla", 
                         command=mostrar_tabla, 
                         font=("Arial", 11), bg="#4CAF50", fg="white", width=14)
btn_calcular_dat.pack(side=tk.LEFT, padx=5)

btn_limpiar_dat = tk.Button(marco_botones_dat, text="Limpiar", 
                        command=limpiar,
                        font=("Arial", 11), bg="#f44336", fg="white", width=10)
btn_limpiar_dat.pack(side=tk.LEFT, padx=5)

# --- Área de resultados ---
texto_resultado_dat = tk.Text(ventana_dat, font=("Courier", 11), width=32, height=13, 
                          state="disabled", bg="#f5f5f5")
texto_resultado_dat.pack(pady=10, padx=20)

# --- Iniciar ---
ventana_dat.mainloop()
