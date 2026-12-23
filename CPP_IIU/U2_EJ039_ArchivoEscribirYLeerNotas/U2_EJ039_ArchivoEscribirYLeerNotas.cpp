#include <iostream>
#include <fstream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    ofstream salida_arch("notas.txt");
    if (!salida_arch) {
        cout << "No se pudo crear el archivo" << endl;
        return 1;
    }

    salida_arch << "Lidia 20" << endl;
    salida_arch << "Juan Carlos 19" << endl;
    salida_arch << "Leo 16" << endl;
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