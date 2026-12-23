import tkinter as tk
from tkinter import messagebox

# --- Variables globales ---
primer_numero_dat = None
operacion_dat = None
esperando_segundo_dat = False

def agregar_digito(digito_dat):
    """Agrega un dígito al display."""
    global esperando_segundo_dat
    if esperando_segundo_dat:
        display_var_dat.set("")
        esperando_segundo_dat = False
    
    actual_dat = display_var_dat.get()
    if actual_dat == "0":
        display_var_dat.set(digito_dat)
    else:
        display_var_dat.set(actual_dat + digito_dat)

def agregar_punto():
    """Agrega el punto decimal si no existe."""
    actual_dat = display_var_dat.get()
    if "." not in actual_dat:
        display_var_dat.set(actual_dat + ".")

def seleccionar_operacion(op_dat):
    """Guarda el primer número y la operación elegida."""
    global primer_numero_dat, operacion_dat, esperando_segundo_dat
    
    try:
        primer_numero_dat = float(display_var_dat.get())
    except ValueError:
        messagebox.showerror("Error", "Número inválido")
        return
    
    operacion_dat = op_dat
    esperando_segundo_dat = True
    lbl_operacion_dat.config(text=f"{primer_numero_dat} {op_dat}")

def calcular():
    """Realiza la operación y muestra el resultado."""
    global primer_numero_dat, operacion_dat, esperando_segundo_dat
    
    if operacion_dat is None or primer_numero_dat is None:
        return
    
    try:
        segundo_numero_dat = float(display_var_dat.get())
    except ValueError:
        messagebox.showerror("Error", "Número inválido")
        return
    
    try:
        if operacion_dat == "+":
            resultado_dat = primer_numero_dat + segundo_numero_dat
        elif operacion_dat == "-":
            resultado_dat = primer_numero_dat - segundo_numero_dat
        elif operacion_dat == "×":
            resultado_dat = primer_numero_dat * segundo_numero_dat
        elif operacion_dat == "÷":
            if segundo_numero_dat == 0:
                messagebox.showerror("Error", "No se puede dividir entre cero")
                limpiar()
                return
            resultado_dat = primer_numero_dat / segundo_numero_dat
        else:
            return
    except Exception as e:
        messagebox.showerror("Error", f"Error en el cálculo: {e}")
        return
    
    # Mostrar resultado (sin .0 si es entero)
    if resultado_dat == int(resultado_dat):
        display_var_dat.set(str(int(resultado_dat)))
    else:
        display_var_dat.set(str(round(resultado_dat, 6)))
    
    lbl_operacion_dat.config(text=f"{primer_numero_dat} {operacion_dat} {segundo_numero_dat} =")
    
    # Reiniciar para la siguiente operación
    primer_numero_dat = None
    operacion_dat = None
    esperando_segundo_dat = False

def limpiar():
    """Reinicia todo."""
    global primer_numero_dat, operacion_dat, esperando_segundo_dat
    display_var_dat.set("0")
    lbl_operacion_dat.config(text="")
    primer_numero_dat = None
    operacion_dat = None
    esperando_segundo_dat = False

def borrar_ultimo():
    """Borra el último dígito."""
    actual_dat = display_var_dat.get()
    if len(actual_dat) > 1:
        display_var_dat.set(actual_dat[:-1])
    else:
        display_var_dat.set("0")

def cambiar_signo():
    """Cambia el signo del número actual."""
    actual_dat = display_var_dat.get()
    if actual_dat and actual_dat != "0":
        if actual_dat.startswith("-"):
            display_var_dat.set(actual_dat[1:])
        else:
            display_var_dat.set("-" + actual_dat)

# --- Ventana principal ---
ventana_dat = tk.Tk()
ventana_dat.title("Calculadora")
ventana_dat.geometry("340x480")
ventana_dat.resizable(False, False)
ventana_dat.configure(bg="#2c3e50")

# --- Variables ---
display_var_dat = tk.StringVar(value="0")

# --- Display ---
marco_display_dat = tk.Frame(ventana_dat, bg="#2c3e50")
marco_display_dat.pack(pady=15, padx=15, fill="x")

lbl_operacion_dat = tk.Label(marco_display_dat, text="", font=("Arial", 11), 
                          bg="#2c3e50", fg="#bdc3c7", anchor="e")
lbl_operacion_dat.pack(fill="x")

lbl_display_dat = tk.Label(marco_display_dat, textvariable=display_var_dat, 
                        font=("Arial", 28, "bold"), 
                        bg="white", fg="#2c3e50", anchor="e", 
                        padx=10, pady=10, relief="sunken", bd=2)
lbl_display_dat.pack(fill="x")

# --- Marco de botones ---
marco_botones_dat = tk.Frame(ventana_dat, bg="#2c3e50")
marco_botones_dat.pack(padx=15, pady=10, fill="both", expand=True)

# Estilos de botones
estilo_numero_dat = {"font": ("Arial", 16, "bold"), "bg": "#ecf0f1", "fg": "#2c3e50",
                 "activebackground": "#bdc3c7", "relief": "raised", "bd": 1}
estilo_operacion_dat = {"font": ("Arial", 16, "bold"), "bg": "#3498db", "fg": "white",
                    "activebackground": "#2980b9", "relief": "raised", "bd": 1}
estilo_igual_dat = {"font": ("Arial", 16, "bold"), "bg": "#27ae60", "fg": "white",
                "activebackground": "#229954", "relief": "raised", "bd": 1}
estilo_limpiar_dat = {"font": ("Arial", 16, "bold"), "bg": "#e74c3c", "fg": "white",
                  "activebackground": "#c0392b", "relief": "raised", "bd": 1}

# --- Fila 0: C, ⌫, +/-, ÷ ---
tk.Button(marco_botones_dat, text="C", command=limpiar, 
          **estilo_limpiar_dat).grid(row=0, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="⌫", command=borrar_ultimo, 
          **estilo_operacion_dat).grid(row=0, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="+/-", command=cambiar_signo, 
          **estilo_operacion_dat).grid(row=0, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="÷", command=lambda: seleccionar_operacion("÷"), 
          **estilo_operacion_dat).grid(row=0, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 1: 7, 8, 9, × ---
tk.Button(marco_botones_dat, text="7", command=lambda: agregar_digito("7"), 
          **estilo_numero_dat).grid(row=1, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="8", command=lambda: agregar_digito("8"), 
          **estilo_numero_dat).grid(row=1, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="9", command=lambda: agregar_digito("9"), 
          **estilo_numero_dat).grid(row=1, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="×", command=lambda: seleccionar_operacion("×"), 
          **estilo_operacion_dat).grid(row=1, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 2: 4, 5, 6, - ---
tk.Button(marco_botones_dat, text="4", command=lambda: agregar_digito("4"), 
          **estilo_numero_dat).grid(row=2, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="5", command=lambda: agregar_digito("5"), 
          **estilo_numero_dat).grid(row=2, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="6", command=lambda: agregar_digito("6"), 
          **estilo_numero_dat).grid(row=2, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="-", command=lambda: seleccionar_operacion("-"), 
          **estilo_operacion_dat).grid(row=2, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 3: 1, 2, 3, + ---
tk.Button(marco_botones_dat, text="1", command=lambda: agregar_digito("1"), 
          **estilo_numero_dat).grid(row=3, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="2", command=lambda: agregar_digito("2"), 
          **estilo_numero_dat).grid(row=3, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="3", command=lambda: agregar_digito("3"), 
          **estilo_numero_dat).grid(row=3, column=2, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="+", command=lambda: seleccionar_operacion("+"), 
          **estilo_operacion_dat).grid(row=3, column=3, sticky="nsew", padx=3, pady=3)

# --- Fila 4: 0, ., = ---
tk.Button(marco_botones_dat, text="0", command=lambda: agregar_digito("0"), 
          **estilo_numero_dat).grid(row=4, column=0, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text=".", command=agregar_punto, 
          **estilo_numero_dat).grid(row=4, column=1, sticky="nsew", padx=3, pady=3)
tk.Button(marco_botones_dat, text="=", command=calcular, 
          **estilo_igual_dat).grid(row=4, column=2, columnspan=2, sticky="nsew", padx=3, pady=3)

# --- Configurar grid para que se expanda ---
for i_dat in range(4):
    marco_botones_dat.columnconfigure(i_dat, weight=1)
for i_dat in range(5):
    marco_botones_dat.rowconfigure(i_dat, weight=1)

# --- Iniciar aplicación ---
ventana_dat.mainloop()
