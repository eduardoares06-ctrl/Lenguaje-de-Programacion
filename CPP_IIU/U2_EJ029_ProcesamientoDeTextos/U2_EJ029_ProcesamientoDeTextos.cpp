#include <iostream>
#include <string>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    string nombre_txt;
    int edad_ent;

    cout << "Ingresa tu edad : ";
    cin >> edad_ent;

    cout << "Ingresa tu nombre completo : ";
    getline(cin >> ws, nombre_txt);

    cout << "Hola " << nombre_txt << " tienes " << edad_ent << " años" << endl;

    return 0;
}