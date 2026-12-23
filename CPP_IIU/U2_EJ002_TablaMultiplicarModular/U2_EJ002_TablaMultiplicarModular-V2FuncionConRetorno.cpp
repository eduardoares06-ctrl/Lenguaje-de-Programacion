// [CORREGIDO] faltaba el limite del for 'i <= ;' (programa incompleto)
#include <iostream>
using namespace std;

int tabla(int n_ent);

int main() {
    int n_ent;
    cout << "Ingrese el numero del cual desea ver la tabla: " << endl;
    cin >> n_ent;

    int total_ent = tabla(n_ent);

    return 0;
}

int tabla(int n_ent) {
    int i;
    for (int i = 1; i <= 10; i++) { 
        cout << n_ent << " * " << i << " = " << n_ent * i << endl;
    }
    return 1;
}