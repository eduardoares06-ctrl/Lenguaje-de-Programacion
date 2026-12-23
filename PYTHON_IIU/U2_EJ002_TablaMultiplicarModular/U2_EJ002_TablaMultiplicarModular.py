# Leer un número entero
n_dat = int(input("Ingresa un número entero: "))

# Mostrar la tabla de multiplicar del 1 al 10
print(f"\nTabla de multiplicar del {n_dat}:")
for i_dat in range(1, 11):
    print(f"{n_dat} x {i_dat} = {n_dat * i_dat}")
