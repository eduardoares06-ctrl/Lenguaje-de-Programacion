#include <iostream>
#include <vector>
#include <algorithm> // Necesario para usar swap()

using namespace std;

// Función para ordenar un vector usando Selection Sort
void selectionSort(vector<int>& arr_arr) {
    int n_ent = arr_arr.size();
    
    for (int i = 0; i < n_ent - 1; i++) {
        // Encontrar el índice del elemento mínimo en la porción no ordenada
        int min_index_ent = i;
        for (int j = i + 1; j < n_ent; j++) {
            if (arr_arr[j] < arr_arr[min_index_ent]) {
                min_index_ent = j;
            }
        }
        
        // Intercambiar el elemento mínimo encontrado con el primer elemento de la sección no ordenada
        if (min_index_ent != i) {
            swap(arr_arr[i], arr_arr[min_index_ent]);
        }
    }
}

// --- Código para probarlo ---
int main() {
    // Datos del ejemplo
    vector<int> numeros_arr = {8, 3, 6, 2, 5};
    
    cout << "Vector original: ";
    for(int num_ent : numeros_arr) cout << num_ent << " ";
    cout << endl;
    
    // Llamamos a la función
    selectionSort(numeros_arr);
    
    cout << "Vector ordenado: ";
    for(int num_ent : numeros_arr) cout << num_ent << " ";
    cout << endl;
    
    return 0;
}