#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    ifstream entrada_arch("datos.txt");
    string linea_txt;
    if (!entrada_arch) {
        cout << "Error";
        return 1;
    }
    while (getline(entrada_arch, linea_txt)) {
        cout << linea_txt << endl;
    }
    entrada_arch.close();

    return 0;
}