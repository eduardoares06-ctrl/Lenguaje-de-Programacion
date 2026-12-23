#include <iostream>
#include <vector>

using namespace std;

int main (){
	int n_ent, i, valor_ent, indice_ent = -1, iteracion_ent = 0;
	int arreglo_arr[100];
	
	cout << "Ingrese la cantidad de elementos del arreglo: ";
	cin >> n_ent; 
	
	cout << "Ingreso de valores: " << endl; 
	
    for (i = 0; i < n_ent; i++) {
        cout << "Elemento [" << i << "]: ";
        cin >> arreglo_arr[i];
        }
	
	cout << "Arreglo : " << endl;
	cout <<  "[ "; 
	
    for (i = 0; i < n_ent; i++) {
        cout << arreglo_arr[i] << " ";
    }
    
	cout << "]" << endl;
	
	cout << "Que valor desea buscar? ";
    cin >> valor_ent;
    

    for (i = 0; i < n_ent; i++) {
        iteracion_ent++;                
        if (arreglo_arr[i] == valor_ent) {
            indice_ent = i;
            break;              
        }
    }
	
    if (indice_ent != -1) {
        cout << "Valor buscado: " << valor_ent << endl;
        cout << "Indice: " << indice_ent << endl;
        cout << "Iteracion: " << iteracion_ent << endl;
        cout << "Contenido:  arreglo[" << indice_ent << "] = " << arreglo_arr[indice_ent] << endl;
    } else {
        cout << "El valor " << valor_ent << " NO se encontro en el arreglo"<<endl;
    }

    return 0;
	
}