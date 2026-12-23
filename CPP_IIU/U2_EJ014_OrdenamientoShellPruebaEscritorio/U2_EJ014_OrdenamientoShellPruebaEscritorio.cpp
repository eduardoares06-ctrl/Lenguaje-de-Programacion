// [CORREGIDO] habia una 't' suelta despues de la ultima llave (no compilaba)
#include <iostream>
using namespace std;

// Muestra el arreglo en pantalla
void mostrarArreglo(int arr_arr[], int n_ent) {
    for (int i = 0; i < n_ent; i++) {
        cout << arr_arr[i] << " ";
    }
    cout << endl;
}

// Ordena el arreglo con el método Shell (inserción con incremento)
void ordenacionShell(int arr_arr[], int n_ent) {
    int paso_ent = 1;

    for (int gap_ent = n_ent / 2; gap_ent > 0; gap_ent /= 2) {
        cout << "\n--- Incremento (gap) = " << gap_ent << " ---" << endl;

        for (int i = gap_ent; i < n_ent; i++) {
            int temp_ent = arr_arr[i];
            int j = i;

            while (j >= gap_ent && arr_arr[j - gap_ent] > temp_ent) {
                arr_arr[j] = arr_arr[j - gap_ent];   // desplaza
                j -= gap_ent;
            }
            arr_arr[j] = temp_ent;               // inserta

            cout << "Paso " << paso_ent++ << " (i = " << i << "): ";
            mostrarArreglo(arr_arr, n_ent);
        }
    }
}

int main() {
    int arr_arr[] = {64, 25, 12, 22, 11};
    int n_ent = sizeof(arr_arr) / sizeof(arr_arr[0]);

    cout << "Arreglo original: ";
    mostrarArreglo(arr_arr, n_ent);

    ordenacionShell(arr_arr, n_ent);

    cout << "\nArreglo ordenado: ";
    mostrarArreglo(arr_arr, n_ent);

    return 0;
}
