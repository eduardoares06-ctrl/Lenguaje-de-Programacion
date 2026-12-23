#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream salida_arch("datos.txt");
    if (!salida_arch) {
        cout << "Error";
        return 1;
    }
    salida_arch << "Hola mundo" << endl;
    salida_arch.close();

    return 0;
}