#include <iostream>
using namespace std;

int a_ent, b_ent;

void calcular(int, int);

int main() {
    cout << "ingrese a: ";
    cin >> a_ent;
    cout << "ingrese b: ";
    cin >> b_ent;
    
    calcular(a_ent, b_ent);
    
    return 0;
}

void calcular(int a_ent, int b_ent){
    cout << "Suma: " << a_ent + b_ent << endl;
    cout << "Resta: " << a_ent - b_ent << endl;
    cout << "Multiplicacion: " << a_ent * b_ent << endl;
    cout << "Division: " << a_ent / b_ent << endl;
}