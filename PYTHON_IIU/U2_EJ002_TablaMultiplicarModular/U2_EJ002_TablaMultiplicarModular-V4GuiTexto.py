import tkinter as tk
from tkinter import messagebox

def calcular_tabla():
    """Genera la tabla de multiplicar del número ingresado."""
    try:
        n_dat = int(entry_n_dat.get())
        txt_resultado_dat.config(state=tk.NORMAL)
        txt_resultado_dat.delete("1.0", tk.END)
        
        txt_resultado_dat.insert(tk.END, f"--- Tabla del {n_dat} ---\n")
        for i_dat in range(1, 11):
            txt_resultado_dat.insert(tk.END, f"{n_dat} x {i_dat} = {n_dat * i_dat}\n")
            
        txt_resultado_dat.config(state=tk.DISABLED)
        
    except ValueError:
        messagebox.showerror("Error", "Por favor, ingresa un número entero válido ")

ventana_dat = tk.Tk()
ventana_dat.title("Tabla de Multiplicar ")
ventana_dat.geometry("325x420")
ventana_dat.configure(bg="#FFF0F5")  
ventana_dat.resizable(False, False)

lbl_titulo_dat = tk.Label(
    ventana_dat, text=" Tablas Mágicas ", 
    font=("Comic Sans MS", 16, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
lbl_titulo_dat.pack(pady=12)

frame_input_dat = tk.Frame(ventana_dat, bg="#FFF0F5")
frame_input_dat.pack(pady=5)

lbl_num_dat = tk.Label(
    frame_input_dat, text="Número:", 
    font=("Segoe UI", 11, "bold"), 
    bg="#FFF0F5", fg="#6B4226"
)
lbl_num_dat.pack(side="left", padx=5)

entry_n_dat = tk.Entry(
    frame_input_dat, font=("Segoe UI", 12), 
    width=8, justify="center", bd=0, 
    relief="flat", highlightbackground="#D8BFD8", highlightthickness=2
)
entry_n_dat.pack(side="left", padx=5)
entry_n_dat.focus_set()

btn_calcular_dat = tk.Button(
    ventana_dat, text="Calcular ", 
    font=("Segoe UI", 11, "bold"), 
    bg="#D8BFD8", fg="white", 
    activebackground="#DA70D6", 
    bd=0, relief="flat", padx=10, pady=3,
    command=calcular_tabla
)
btn_calcular_dat.pack(pady=10)

txt_resultado_dat = tk.Text(
    ventana_dat, font=("Segoe UI", 11), 
    width=26, height=12, 
    bg="#FFF8F8", fg="#6B4226", 
    bd=0, relief="flat",
    state=tk.DISABLED
)
txt_resultado_dat.pack(pady=5)

ventana_dat.mainloop()
