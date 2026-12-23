#include <iostream>
#include <cstring>
using namespace std;

int main() {
    char nombre_arr[30];
    char apellido_arr[30];
    char completo_arr[60];

    cout << "Nombre: ";
    cin.getline(nombre_arr, 30); // lee hasta 29 caracteres + '\0'
    cout << "Apellido: ";
    cin.getline(apellido_arr, 30);

    cout << "Tu nombre tiene " << strlen(nombre_arr) << " letras" << endl;

    strcpy(completo_arr, nombre_arr);      // completo = nombre
    strcat(completo_arr, " ");          // completo = completo + " "
    strcat(completo_arr, apellido_arr);     // completo = completo + apellido
    cout << "Nombre completo: " << completo_arr << endl;

    if (strcmp(nombre_arr, "Edith") == 0)
        cout << "Hola, Edith!" << endl;
    else
        cout << "No eres Edith" << endl;

    return 0;
}
