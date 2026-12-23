#include <iostream>
#include <vector>

using namespace std;

void leerArreglo(int arreglo_arr[], int n_ent) {
    cout << "Ingreso de valores: " << endl;
    for (int i = 0; i < n_ent; i++) {
        cout << "Elemento [" << i+1 << "]: ";
        cin >> arreglo_arr[i];
    }
}
 
void mostrarArreglo(int arreglo_arr[], int n_ent) {
    cout << "Arreglo : " << endl;
    cout << "[ ";
    for (int i = 0; i < n_ent; i++) {
        cout << arreglo_arr[i] << " ";
    }
    cout << "]" << endl;
}

int busquedaSecuencial(int arreglo_arr[], int n_ent, int valor_ent, int& iteracion_obj) {
    int indice_ent = -1;
    iteracion_obj = 0;
    for (int i = 0; i < n_ent; i++) {
        iteracion_obj++;
        if (arreglo_arr[i] == valor_ent) {
            indice_ent = i;
            break;
        }
    }
    return indice_ent;
}

void mostrarResultado(int arreglo_arr[], int valor_ent, int indice_ent, int iteracion_ent) {
    if (indice_ent != -1) {
        cout << "Valor buscado: " << valor_ent << endl;
        cout << "Indice: " << indice_ent << endl;
        cout << "Iteracion: " << iteracion_ent << endl;
        cout << "Contenido:  arreglo[" << indice_ent << "] = " << arreglo_arr[indice_ent] << endl;
    } else {
        cout << "El valor " << valor_ent << " NO se encontro en el arreglo" << endl;
    }
}

int main() {
    int n_ent, valor_ent, iteracion_ent;
    int arreglo_arr[100];

    cout << "Ingrese la cantidad de elementos del arreglo: ";
    cin >> n_ent;

    leerArreglo(arreglo_arr, n_ent);
    mostrarArreglo(arreglo_arr, n_ent);

    cout << "Que valor desea buscar? ";
    cin >> valor_ent;

    int indice_ent = busquedaSecuencial(arreglo_arr, n_ent, valor_ent, iteracion_ent);
    mostrarResultado(arreglo_arr, valor_ent, indice_ent, iteracion_ent);

    return 0;
}