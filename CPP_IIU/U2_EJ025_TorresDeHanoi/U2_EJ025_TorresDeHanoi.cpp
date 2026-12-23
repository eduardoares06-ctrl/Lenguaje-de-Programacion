
#include <iostream>
using namespace std;

void Hanoi(int n_ent, char a_car, char b_car, char c_car) {
    if (n_ent == 1) {
        cout << "Mover disco 1 de " << a_car
             << " hacia " << c_car << endl;
    }
    else {
        Hanoi(n_ent - 1, a_car, c_car, b_car);

        cout << "Mover disco " << n_ent << " de "
             << a_car << " hacia " << c_car << endl;

        Hanoi(n_ent - 1, b_car, a_car, c_car);
    }
}

int main() {
    int n_ent;

    cout << "TORRES DE HANOI" << endl;
    cout << "Ingrese el numero de discos: ";
    cin >> n_ent;

    Hanoi(n_ent, 'A', 'B', 'C');

    cout << "Total de movimientos: "
         << (1 << n_ent) - 1 << endl;

    return 0;
}
