#include <iostream>
using namespace std;

int calcularSuma(int n_ent);

int main() {
    int total_ent = calcularSuma(10);
    cout << "La suma total del 1 al 10 es : " << total_ent << endl;

    return 0;
}

int calcularSuma(int n_ent) {
    int suma_ent = 0, i;
    for (int i = 1; i <= n_ent; i++){
    	cout << i <<endl;
        suma_ent += i;
	}
    return suma_ent;
}