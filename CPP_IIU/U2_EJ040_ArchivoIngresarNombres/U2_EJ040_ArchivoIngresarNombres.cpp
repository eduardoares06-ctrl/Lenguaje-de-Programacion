#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main() {
    int cantidad_ent;
    cout << "Cuantos nombres deseas ingresar?: ";
    cin >> cantidad_ent;
    cin.ignore(); 

    ofstream salida_arch("notas.txt");
    if (!salida_arch) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    string nombre_txt;
    for (int i = 1; i <= cantidad_ent; i++) {
        cout << "Nombre " << i << ": ";
        getline(cin, nombre_txt);
        salida_arch << nombre_txt << endl;
    }
    salida_arch.close();

    ifstream entrada_arch("notas.txt");
    if (!entrada_arch) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string linea_txt;
    int num_lin_ent = 1;
    
    while (getline(entrada_arch, linea_txt)) {
        cout << "Linea " << num_lin_ent << ": " << linea_txt << endl;
        num_lin_ent++;
    }
    entrada_arch.close();

    return 0;
}