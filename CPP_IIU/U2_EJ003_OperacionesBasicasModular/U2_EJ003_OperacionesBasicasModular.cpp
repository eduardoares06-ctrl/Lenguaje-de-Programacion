#include <iostream>
using namespace std;

// Variables globales
int a_ent, b_ent;

// Prototipos de funciones
void sumar(int, int);
void restar(int, int);
void multiplicar(int, int);
void dividir(int, int);

int main(){
    cout << "Ingrese el numero a : ";
    cin >> a_ent;
    
    cout << "Ingrese el numero b : ";
    cin >> b_ent;

    sumar(a_ent, b_ent);
    restar(a_ent, b_ent);
    multiplicar(a_ent, b_ent);
    dividir(a_ent, b_ent);

    return 0;
}

void sumar(int a_ent, int b_ent){
    cout << "Suma: " << a_ent + b_ent << endl;
}

void restar(int a_ent, int b_ent){
    cout << "Resta: " << a_ent - b_ent << endl;
}

void multiplicar(int a_ent, int b_ent){
    cout << "Multiplicacion: " << a_ent * b_ent << endl;
}

void dividir(int a_ent, int b_ent){
    if (b_ent == 0)
        cout << "Division:       Error: no se puede dividir entre cero." << endl;
    else
        cout << "Division:       " << (float)a_ent / b_ent << endl;
}