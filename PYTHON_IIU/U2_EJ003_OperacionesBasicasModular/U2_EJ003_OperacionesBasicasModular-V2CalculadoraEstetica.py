import tkinter as tk
from tkinter import messagebox

def agregar_numero(num_dat):
    """Agrega un dígito al campo de texto enfocado actualmente."""
    campo_actual_dat = ventana_dat.focus_get()
    if campo_actual_dat in (entry1_dat, entry2_dat):
        campo_actual_dat.insert(tk.END, str(num_dat))

def borrar_campo():
    """Limpia el campo de texto activo o ambos si ninguno está seleccionado."""
    campo_actual_dat = ventana_dat.focus_get()
    if campo_actual_dat in (entry1_dat, entry2_dat):
        campo_actual_dat.delete(0, tk.END)
    else:
        entry1_dat.delete(0, tk.END)
        entry2_dat.delete(0, tk.END)

def calcular(operacion_dat):
    """Realiza el cálculo indicado."""
    try:
        val1_dat = float(entry1_dat.get())
        val2_dat = float(entry2_dat.get())

        if operacion_dat == '+':
            res_dat = val1_dat + val2_dat
        elif operacion_dat == '-':
            res_dat = val1_dat - val2_dat
        elif operacion_dat == '*':
            res_dat = val1_dat * val2_dat
        elif operacion_dat == '/':
            if val2_dat == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero ")
                return
            res_dat = val1_dat / val2_dat

        if res_dat.is_integer():
            lbl_resultado_dat.config(text=f"Resultado: {int(res_dat)}")
        else:
            lbl_resultado_dat.config(text=f"Resultado: {res_dat:.2f}")

    except ValueError:
        messagebox.showwarning("Atención", "Por favor ingresa números en ambos campos ")

ventana_dat = tk.Tk()
ventana_dat.title("Calculadora Estética ")
ventana_dat.geometry("360x520")
ventana_dat.configure(bg="#FFF0F5")
ventana_dat.resizable(False, False)

CTE_COLOR_BOTON_NUM = "#FFE4E1"  
CTE_COLOR_BOTON_OP = "#FADADD" 
CTE_COLOR_TEXTO = "#6B4226"   
CTE_COLOR_ACCENTO = "#D8BFD8"    

lbl_titulo_dat = tk.Label(
    ventana_dat, text=" Calculadora ", 
    font=("Comic Sans MS", 18, "bold"), 
    bg="#FFF0F5", fg="#B565A7"
)
lbl_titulo_dat.pack(pady=10)

frame_entradas_dat = tk.Frame(ventana_dat, bg="#FFF0F5")
frame_entradas_dat.pack(pady=5)

tk.Label(frame_entradas_dat, text="Número 1:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=0, column=0, padx=5, pady=5)
entry1_dat = tk.Entry(frame_entradas_dat, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
entry1_dat.grid(row=0, column=1, padx=5, pady=5)
entry1_dat.focus_set()  

tk.Label(frame_entradas_dat, text="Número 2:", font=("Segoe UI", 10, "bold"), bg="#FFF0F5", fg="#B565A7").grid(row=1, column=0, padx=5, pady=5)
entry2_dat = tk.Entry(frame_entradas_dat, font=("Segoe UI", 12), width=10, justify="center", bd=0, relief="flat", highlightbackground="#D8BFD8", highlightthickness=2)
entry2_dat.grid(row=1, column=1, padx=5, pady=5)

lbl_resultado_dat = tk.Label(
    ventana_dat, text="Resultado: -", 
    font=("Segoe UI", 14, "bold"), 
    bg="#FFF0F5", fg="#8B008B"
)
lbl_resultado_dat.pack(pady=15)

# Teclado Numérico
frame_teclado_dat = tk.Frame(ventana_dat, bg="#FFF0F5")
frame_teclado_dat.pack()

botones_dat = [
    ('7', 0, 0), ('8', 0, 1), ('9', 0, 2),
    ('4', 1, 0), ('5', 1, 1), ('6', 1, 2),
    ('1', 2, 0), ('2', 2, 1), ('3', 2, 2),
    ('0', 3, 1)
]

for (texto_dat, fila_dat, col_dat) in botones_dat:
    btn_dat = tk.Button(
        frame_teclado_dat, text=texto_dat, font=("Segoe UI", 12, "bold"),
        width=5, height=1, bg=CTE_COLOR_BOTON_NUM, fg=CTE_COLOR_TEXTO,
        activebackground="#FFC0CB", bd=0, relief="flat",
        command=lambda t_dat=texto_dat: agregar_numero(t_dat)
    )
    btn_dat.grid(row=fila_dat, column=col_dat, padx=4, pady=4)

btn_borrar_dat = tk.Button(
    frame_teclado_dat, text="C ", font=("Segoe UI", 11, "bold"),
    width=5, height=1, bg="#FFB6C1", fg="white",
    activebackground="#FF69B4", bd=0, relief="flat",
    command=borrar_campo
)
btn_borrar_dat.grid(row=3, column=0, padx=4, pady=4)

btn_punto_dat = tk.Button(
    frame_teclado_dat, text=".", font=("Segoe UI", 12, "bold"),
    width=5, height=1, bg=CTE_COLOR_BOTON_NUM, fg=CTE_COLOR_TEXTO,
    activebackground="#FFC0CB", bd=0, relief="flat",
    command=lambda: agregar_numero('.')
)
btn_punto_dat.grid(row=3, column=2, padx=4, pady=4)

frame_operaciones_dat = tk.Frame(ventana_dat, bg="#FFF0F5")
frame_operaciones_dat.pack(pady=15)

ops_dat = [('＋', '+'), ('－', '-'), ('×', '*'), ('÷', '/')]
for text_sym_dat, symbol_dat in ops_dat:
    btn_op_dat = tk.Button(
        frame_operaciones_dat, text=text_sym_dat, font=("Segoe UI", 14, "bold"),
        width=4, height=1, bg=CTE_COLOR_ACCENTO, fg="white",
        activebackground="#DA70D6", bd=0, relief="flat",
        command=lambda s_dat=symbol_dat: calcular(s_dat)
    )
    btn_op_dat.pack(side="left", padx=5)

ventana_dat.mainloop()
