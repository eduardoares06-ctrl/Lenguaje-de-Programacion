#include <iostream>
#include <string>

using namespace std;

int main()
{
    std::cout << "Hello World" << endl;
    string correo_txt = "katerinebaldarrago@unap.edu.pe";

    cout << "Longitud: " << correo_txt.length() << endl;
    cout << "Primer Caracter: " << correo_txt[0] << endl;
    cout << "Ultimo Caracter: " << correo_txt[correo_txt.length() - 1] << endl;

    size_t pos_ent = correo_txt.find('@');
    if (pos_ent != string::npos) {
        string usuario_txt = correo_txt.substr(0, pos_ent);
        string dominio_txt = correo_txt.substr(pos_ent + 1);
        cout << "Usuario: " << usuario_txt << endl;
        cout << "Dominio: " << dominio_txt << endl;
    }

    return 0;
}