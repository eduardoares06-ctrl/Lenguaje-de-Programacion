#include <iostream>
#include <string>

using namespace std;

int main() {
    cout << "OPERACIONES BASICAS" << endl;
    string correo_txt = "liciachurata@unap.edu.pe";
    cout << "Longitud: " << correo_txt.length() << endl;
    cout << "Primer caracter: " << correo_txt[0] << endl;
    cout << "Ultimo caracter: " << correo_txt[correo_txt.length() - 1] << endl;

    size_t pos_ent = correo_txt.find('@');
    if (pos_ent != string::npos) {
        string usuario_txt = correo_txt.substr(0, pos_ent);
        string dominio_txt = correo_txt.substr(pos_ent + 1);
        cout << "Usuario: " << usuario_txt << endl;
        cout << "Dominio: " << dominio_txt << endl;
    }

    string saludo_txt = "Hola";
    saludo_txt = saludo_txt + ", " + "mundo";
    saludo_txt += "!";
    cout << saludo_txt << endl;
    
    string frase_txt = "Me gusta Python";
    frase_txt.replace(frase_txt.find("Python"),6, "C++");
    cout << frase_txt << endl;
    
    frase_txt.insert(9, "mucho ");
    cout << frase_txt << endl;
    
    frase_txt.erase(9,6);
    cout << frase_txt << endl;

    return 0;
}