#include <iostream>
using namespace std;

//variable global 
int n_ent; 

//prototipo de la funcion 
void mostrarTabla(int);

int main(){
    cout << "Ingrese un numero (1 al 9) ";
    cin >> n_ent; 
    cout << "\nTabla de multiplicar del : " << n_ent << "\n";
    mostrarTabla(n_ent);
    return 0;
}

//funcion que muestra la tabla de multiplicar 
void mostrarTabla(int n_ent){
    int i; // Variable Local 
    for (i = 1; i <= 10; i++)   
    {
        cout << n_ent << " * " << i << " = " << n_ent*i << endl;
    }
}