#include <iostream>

using namespace std;

int main() {
    int arreglo_arr[5] = {64, 25, 12, 22, 11};
    int buscar_ent;
    cout << "BUSQUEDA SECUENCIAL" << endl;
    cout << "Ingrese el numero que desea buscar: ";
    cin >> buscar_ent;
    cout << "Arreglo: [64, 25, 12, 22, 11]" << endl;
    cout << "Buscar: " << buscar_ent << endl << endl;
    
    cout << "iteracion\t i\t arreglo[i]\t " << endl;
    int encontrado_ent = 0; 
    for (int i = 0; i < 5; i++) {
        int iteracion_ent = i + 1;
        
        if (arreglo_arr[i] == buscar_ent) {
            cout << iteracion_ent << "\t\t " << i << "\t " << arreglo_arr[i] << "\t\t Si" << endl;
            cout << endl << "Elemento encontrado:" << endl;
            cout << "indice: " << i << endl;
            cout << "iteracion: " << iteracion_ent << endl;
            cout << "contenido: " << arreglo_arr[i] << endl;
            encontrado_ent = 1; 
            break;
        } else {
            cout << iteracion_ent << "\t\t " << i << "\t " << arreglo_arr[i] << "\t\t No" << endl;
        }
    }
    if (encontrado_ent == 0) {
        cout << endl << "El numero " << buscar_ent << " no se encuentra en el arreglo." << endl;
    }
    
    return 0;
}