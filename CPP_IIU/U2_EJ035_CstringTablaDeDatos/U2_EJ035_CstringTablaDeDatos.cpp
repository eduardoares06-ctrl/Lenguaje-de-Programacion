#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char nombre_arr[30];
    char apellido_paterno_arr[30];
    char apellido_materno_arr[30];
    double nota_dec;
    int edad_ent;

    cout << "Nombre: ";
    cin.getline(nombre_arr, 30);

    cout << "Apellido paterno: ";
    cin.getline(apellido_paterno_arr, 30);

    cout << "Apellido materno: ";
    cin.getline(apellido_materno_arr, 30);

    cout << "Nota: ";
    cin >> nota_dec;

 	cout << "Edad: ";
    cin >> edad_ent;
    
    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\t\tEdad\n";
    cout << nombre_arr << "\t" << apellido_paterno_arr << "\t" << apellido_materno_arr << "\t" << nota_dec << "\t\t" << edad_ent << "\n";

    return 0;
}