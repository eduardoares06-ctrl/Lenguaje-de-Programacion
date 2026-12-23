#include <iostream>

using namespace std;
int main() {
    int n_ent, buscar_ent;
    int arreglo_arr[100]; 
    cout << "Ingrese la cantidad de numeros a ingresar: ";
    cin >> n_ent;
    cout << "Ingrese los " << n_ent << " numeros:" << endl;
    for (int i = 0; i < n_ent; i++) {
        cout << "Numero [" << i<< "]: ";
        cin >> arreglo_arr[i];
    }
    cout << "\nIngrese el numero que va a buscar: ";
    cin >> buscar_ent;
    cout << "Arreglo ingresado: [";
    for (int i = 0; i < n_ent; i++) {
        cout << arreglo_arr[i];
        if (i < n_ent - 1)
            cout << ", ";
    }
    cout << "]" << endl;
    cout << "Buscar: " << buscar_ent << endl << endl;
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int encontrado_ent = 0;
    for (int i = 0; i < n_ent; i++) {
        int iteracion_ent = i + 1;
        if (arreglo_arr[i] == buscar_ent) {
            cout << iteracion_ent << "\t\t " << i << "\t " << arreglo_arr[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << iteracion_ent << endl;
            cout << "contenido: " << arreglo_arr[i] << endl;
            encontrado_ent = 1;
            break;
        } else 
            cout << iteracion_ent << "\t\t " << i << "\t " << arreglo_arr[i] << "\t\t No" << endl;
    }
    if (encontrado_ent == 0)
        cout << endl << "El numero " << buscar_ent << " no se encuentra en el arreglo." << endl;
    return 0;
}