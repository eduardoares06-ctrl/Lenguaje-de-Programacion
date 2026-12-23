#include <iostream>

using namespace std;

int main() {
    int n_ent;
	int arr_arr[100];
    cout << "Cuantos numeros quieres ordenar:  ";
    cin >> n_ent;

    cout << "Ingresa los numeros:\n";
    for (int i = 0; i < n_ent; i++) {
        cout << "Numero " << i + 1 << ": ";
        cin >> arr_arr[i];
    }
    for (int i = 0; i < n_ent - 1; i++) {
        int pos_menor_ent = i;

        for (int j = i + 1; j < n_ent; j++) {
            if (arr_arr[j] < arr_arr[pos_menor_ent]) {
                pos_menor_ent = j;
            }
        }

        if (pos_menor_ent != i) {
            int aux_ent = arr_arr[i];
            arr_arr[i] = arr_arr[pos_menor_ent];
            arr_arr[pos_menor_ent] = aux_ent;
        }
    }
    cout << "\nEl arreglo ordenado es: ";
    for (int i = 0; i < n_ent; i++) {
        cout << arr_arr[i] << " ";
    }
    return 0;
}