#include <iostream>
using namespace std;
void Fibonacci(int n_ent);

int main() {
    int n_ent;

    cout << "Ingrese la cantidad de terminos: ";
    cin >> n_ent;

    if (n_ent > 0) {
        Fibonacci(n_ent);
    } else {
        cout << "Por favor, ingrese un numero mayor a 0." << endl;
    }

    return 0;
}

void Fibonacci(int n_ent) {
    int a_ent = 0, b_ent = 1, c_ent;
    int i = 1;

    do {
        if (i == 1) {
            cout << a_ent << " ";
        } else if (i == 2) {
            cout << b_ent << " ";
        } else {
            c_ent = a_ent + b_ent;
            a_ent = b_ent;
            b_ent = c_ent;
            cout << c_ent << " ";
        }
        i++;
    } while (i <= n_ent);

    cout << endl;
}