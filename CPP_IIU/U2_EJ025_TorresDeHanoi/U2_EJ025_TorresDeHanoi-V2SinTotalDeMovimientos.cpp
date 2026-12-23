#include <iostream>

using namespace std;

void hanoi(int n_ent, char origen_car, char auxiliar_car, char destino_car) {
    if (n_ent == 1) {
        cout << "Mover disco 1 de " << origen_car << " a " << destino_car << endl;
        return;
    }
    hanoi(n_ent - 1, origen_car, destino_car, auxiliar_car);
    cout << "Mover disco " << n_ent << " de " << origen_car << " a " << destino_car << endl;
    hanoi(n_ent - 1, auxiliar_car, origen_car, destino_car);
}

int main() {
    int n_ent;
    cout << "Ingrese el numero de discos: ";
    cin >> n_ent;
    hanoi(n_ent, 'A', 'B', 'C');
    return 0;
}