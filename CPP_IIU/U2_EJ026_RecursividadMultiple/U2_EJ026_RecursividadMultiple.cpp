#include <iostream>

using namespace std;

long long esc(int n_ent) {
    if (n_ent == 1) {
        return 1;
    }
    if (n_ent == 2) {
        return 2;
    }
    return esc(n_ent - 1) + esc(n_ent - 2);
}

int main() {
    int n_ent;
    cout << "Ingresa el valor de n: ";
    cin >> n_ent;

    if (n_ent <= 0) {
        cout << "Por favor, ingresa un numero entero positivo." << endl;
        return 1;
    }

    cout << "Resultado: " << esc(n_ent) << endl;
    return 0;
}