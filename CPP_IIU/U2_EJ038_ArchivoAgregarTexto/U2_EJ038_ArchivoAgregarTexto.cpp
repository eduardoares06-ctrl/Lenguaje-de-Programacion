#include <iostream>
#include <fstream>
using namespace std;

int main() {
    ofstream salida_arch("datoswii.txt", ios::app);
    if (!salida_arch) {
        cout << "Error";
        return 1;
    }
    salida_arch << "Katerine Angela" << endl;
    salida_arch.close();

    return 0;
}