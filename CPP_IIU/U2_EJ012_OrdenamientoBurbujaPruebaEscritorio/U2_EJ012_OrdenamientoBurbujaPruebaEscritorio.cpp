#include <iostream>
using namespace std;

const int n_cte = 5;

// Muestra el arreglo con el formato [a, b, c, d, e]
void mostrarArreglo(int numeros_arr[], int n_ent) {
    cout << "[";
    for (int k = 0; k < n_ent; k++) {
        cout << numeros_arr[k];
        if (k < n_ent - 1) cout << ", ";
    }
    cout << "]";
}

// Intercambia dos elementos del arreglo
void intercambiar(int numeros_arr[], int a_ent, int b_ent) {
    int aux_ent = numeros_arr[a_ent];
    numeros_arr[a_ent] = numeros_arr[b_ent];
    numeros_arr[b_ent] = aux_ent;
}

// Ordena el arreglo con el método burbuja (muestra cada paso como en la prueba de escritorio)
void ordenarBurbuja(int numeros_arr[], int n_ent) {
    for (int i = 0; i < n_ent - 1; i++) {
        cout << "\nPasada " << i + 1 << " (cuando i=" << i << ") j varia 0 a " << n_ent - 2 - i << endl;

        for (int j = 0; j < n_ent - 1 - i; j++) {
            cout << "  j=" << j << ": " << numeros_arr[j] << ">" << numeros_arr[j + 1] << "? ";

            if (numeros_arr[j] > numeros_arr[j + 1]) {
                intercambiar(numeros_arr, j, j + 1);
                cout << "Si, intercambio <-> ";
                mostrarArreglo(numeros_arr, n_ent);
                cout << endl;
            } else {
                cout << "No" << endl;
            }
        }

        cout << "  Resultado: ";
        mostrarArreglo(numeros_arr, n_ent);
        cout << endl;
    }
}

int main() {
    int numeros_arr[n_cte] = {64, 25, 12, 22, 11};

    cout << "Numeros originales: ";
    mostrarArreglo(numeros_arr, n_cte);
    cout << endl;

    ordenarBurbuja(numeros_arr, n_cte);

    cout << "\nResultado final: ";
    mostrarArreglo(numeros_arr, n_cte);
    cout << endl;

    return 0;
}