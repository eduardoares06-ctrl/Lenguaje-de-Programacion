#include <iostream>
using namespace std;

int contador_ent = 0; // numero de particion

void mostrar(int datos_arr[], int n_ent) {
    cout << "[";
    for (int k = 0; k < n_ent; k++) {
        cout << datos_arr[k];
        if (k < n_ent - 1) cout << ",";
    }
    cout << "]";
}

void intercambiar(int &a_obj, int &b_obj) {
    int aux_ent = a_obj;
    a_obj = b_obj;
    b_obj = aux_ent;
}

// Particion (Lomuto): el pivote es el ultimo elemento del tramo
int particion(int datos_arr[], int n_ent, int inicio_ent, int fin_ent) {
    contador_ent++;
    int pivote_ent = datos_arr[fin_ent];
    int i = inicio_ent - 1;

    cout << "\nParticion " << contador_ent << ": tramo [" << inicio_ent << ".." << fin_ent
         << "], pivote = " << pivote_ent << ", i = " << i << endl;

    for (int j = inicio_ent; j < fin_ent; j++) {
        cout << "   j = " << j << " : " << datos_arr[j] << " <= " << pivote_ent << "? ";
        if (datos_arr[j] <= pivote_ent) {
            i++;
            intercambiar(datos_arr[i], datos_arr[j]);
            cout << "Si -> i = " << i << ", intercambio datos[" << i << "] <-> datos[" << j << "]" << endl;
        } else {
            cout << "No" << endl;
        }
    }

    int p_ent = i + 1;
    cout << "\n   P = i + 1 => P = " << i << "+1 = " << p_ent
         << ", intercambio datos[" << p_ent << "] <-> datos[" << fin_ent << "]" << endl;
    cout << "   " << datos_arr[p_ent] << " <-> " << datos_arr[fin_ent] << endl;
    intercambiar(datos_arr[p_ent], datos_arr[fin_ent]);

    cout << "   Resultado : ";
    mostrar(datos_arr, n_ent);
    cout << endl;

    return p_ent;
}

void quickSort(int datos_arr[], int n_ent, int inicio_ent, int fin_ent) {
    if (inicio_ent < fin_ent) {
        int p_ent = particion(datos_arr, n_ent, inicio_ent, fin_ent);
        quickSort(datos_arr, n_ent, inicio_ent, p_ent - 1);  // sublista izquierda
        quickSort(datos_arr, n_ent, p_ent + 1, fin_ent);     // sublista derecha
    }
}

int main() {
    int datos_arr[] = {64, 25, 12, 22, 11};
    int n_ent = sizeof(datos_arr) / sizeof(datos_arr[0]);

    cout << "Arreglo original: ";
    mostrar(datos_arr, n_ent);
    cout << endl;

    quickSort(datos_arr, n_ent, 0, n_ent - 1);

    cout << "\nArreglo ordenado: ";
    mostrar(datos_arr, n_ent);
    cout << endl;

    return 0;
}