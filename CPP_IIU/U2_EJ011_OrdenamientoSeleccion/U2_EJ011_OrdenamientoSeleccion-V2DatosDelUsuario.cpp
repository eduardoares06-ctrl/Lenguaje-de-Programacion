#include <iostream>
#include <vector>
#include <algorithm> 

using namespace std;

void selectionSort(vector<int>& arr_arr) {
    int n_ent = arr_arr.size();
    
    for (int i = 0; i < n_ent - 1; i++) {
        
        int min_index_ent = i;
        for (int j = i + 1; j < n_ent; j++) {
            if (arr_arr[j] < arr_arr[min_index_ent]) {
                min_index_ent = j;
            }
        }
        
        
        if (min_index_ent != i) {
            swap(arr_arr[i], arr_arr[min_index_ent]);
        }
    }
}

int main() {
    int cantidad_ent;
    
    cout << "Cuantos numeros deseas ingresar?: ";
    cin >> cantidad_ent;
   
    vector<int> numeros_arr(cantidad_ent);
    
    cout << "Ingresa los " << cantidad_ent << " numeros :" << endl;
    for (int i = 0; i < cantidad_ent; i++) {
        cout << "Numero [" << i + 1 << "]: ";
        cin >> numeros_arr[i];
    }
    
    cout << "\nVector original: [ ";
    for (int num_ent : numeros_arr) {
        cout << num_ent << " ";
    }
    cout << "]" << endl;
    
    selectionSort(numeros_arr);
    
    cout << "Vector ordenado: [ ";
    for (int num_ent : numeros_arr) {
        cout << num_ent << " ";
    }
    cout << "]" << endl;
    
    return 0;
}