// [CORREGIDO] las variables 'nom', 'pat' y 'mat' no existian; se usan nombre, apPaterno y apMaterno (no compilaba)
#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char nombre_arr[30];
    char ap_paterno_arr[30];
    char ap_materno_arr[30];
    double nota_dec;

    cout << "Nombre: ";
    cin.getline(nombre_arr, 30);

    cout << "Apellido paterno: ";
    cin.getline(ap_paterno_arr, 30);

    cout << "Apellido materno: ";
    cin.getline(ap_materno_arr, 30);

    cout << "Nota: ";
    cin >> nota_dec;

    cout << "\nNombre\t\tPaterno\t\tMaterno\t\tNota\n";
    cout << nombre_arr << "\t\t" << ap_paterno_arr << "\t\t" << ap_materno_arr << "\t\t" << nota_dec << "\n";

    return 0;
}