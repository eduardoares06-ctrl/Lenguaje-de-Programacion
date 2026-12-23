try:
    n_dat = int(input("Ingresa un número entero: "))
    
    print(f"\n--- Tabla de multiplicar del {n_dat} ---")
    for i_dat in range(1, 11):
        print(f"{n_dat} x {i_dat} = {n_dat * i_dat}")
        
except ValueError:
    print("Por favor, ingresa un número entero válido.")
