#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ofstream salida_arch("notas.txt");
    if (!salida_arch) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    salida_arch << "Licia 20" << endl;
    salida_arch << "Juan Carlos 19" << endl;
    salida_arch << "Jose 15" << endl;
    salida_arch.close();

    // Leer el archivo linea por linea
    ifstream entrada_arch("notas.txt");
    string linea_txt;
    if (!entrada_arch) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    while (getline(entrada_arch, linea_txt)) {
        cout << linea_txt << endl;
    }
    entrada_arch.close();

    return 0;
}