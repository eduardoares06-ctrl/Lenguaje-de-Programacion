#include <iostream>

using namespace std;

int main() {
    int arr_arr[] = {8, 3, 6, 2, 5};
    int n_ent = sizeof(arr_arr) / sizeof(arr_arr[0]);

    cout << "ORDENAMIENTO POR SELECCION (SELECTION SORT) " << endl;
    cout << "Arreglo original: ";
    for (int i = 0; i < n_ent; i++) {
        cout << arr_arr[i] << " ";
    }

    for (int i = 0; i < n_ent - 1; i++) {
        int min_index_ent = i;
        for (int j = i + 1; j < n_ent; j++) {
            if (arr_arr[j] < arr_arr[min_index_ent]) {
                min_index_ent = j;
            }
        }

        if (min_index_ent != i) {
            int aux_ent = arr_arr[i];
            arr_arr[i] = arr_arr[min_index_ent];
            arr_arr[min_index_ent] = aux_ent;
        }

        cout << "\nPaso " << (i + 1) << ": ";
        for (int k = 0; k < n_ent; k++) {
            cout << arr_arr[k] << " ";
        }
        cout << endl;
    }

    cout << "Arreglo ordenado: ";
    for (int i = 0; i < n_ent; i++) {
        cout << arr_arr[i] << " ";
    }
    cout << endl;

    return 0;
}