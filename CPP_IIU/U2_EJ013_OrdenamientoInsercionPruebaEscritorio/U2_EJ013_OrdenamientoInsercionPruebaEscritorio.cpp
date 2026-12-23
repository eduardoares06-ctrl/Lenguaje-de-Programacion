#include <iostream>
using namespace std;

// Muestra el arreglo
void imprimirArreglo(int arr_arr[], int n_ent) {
    for (int i = 0; i < n_ent; i++)
        cout << arr_arr[i] << " ";
    cout << endl;
}

// Ordenación por inserción con prueba de escritorio
void ordenacionInsercion(int arr_arr[], int n_ent) {
    int total_desplazamientos_ent = 0;

    for (int i = 1; i < n_ent; i++) {
        int clave_ent = arr_arr[i];
        int j = i - 1;
        int paso_ent = 1;

        cout << "PASADA " << i << ": i = " << i
             << ", clave = " << clave_ent << ", j = " << j << endl;

        // Desplaza los elementos mayores que la clave
        while (j >= 0 && arr_arr[j] > clave_ent) {
            cout << "  Paso " << paso_ent << ": j = " << j << " -> "
                 << arr_arr[j] << " > " << clave_ent << " (verdadero) -> arr["
                 << j + 1 << "] = arr[" << j << "] -> ";
            arr_arr[j + 1] = arr_arr[j];
            j--;
            paso_ent++;
            total_desplazamientos_ent++;
            imprimirArreglo(arr_arr, n_ent);
        }

        // Motivo por el que terminó el while
        if (j >= 0)
            cout << "  Paso " << paso_ent << ": j = " << j << " -> "
                 << arr_arr[j] << " > " << clave_ent << " (falso) -> sale del while" << endl;
        else
            cout << "  Paso " << paso_ent << ": j = -1 -> sale del while" << endl;

        // Inserta la clave en su posición
        arr_arr[j + 1] = clave_ent;
        cout << "  Insercion: arr[" << j + 1 << "] = " << clave_ent << endl;
        cout << "  Resultado: ";
        imprimirArreglo(arr_arr, n_ent);
        cout << endl;
    }

    cout << "Total de desplazamientos: " << total_desplazamientos_ent << endl;
}

int main() {
    int datos_arr[] = {64, 25, 12, 22, 11};
    int n_ent = sizeof(datos_arr) / sizeof(datos_arr[0]);

    cout << "Arreglo original: ";
    imprimirArreglo(datos_arr, n_ent);
    cout << endl;

    ordenacionInsercion(datos_arr, n_ent);

    cout << "\nArreglo ordenado: ";
    imprimirArreglo(datos_arr, n_ent);

    return 0;
}