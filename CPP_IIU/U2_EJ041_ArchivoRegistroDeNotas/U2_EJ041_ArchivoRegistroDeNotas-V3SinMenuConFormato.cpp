#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>

using namespace std;

int main() {
    int cantidad_ent;
    cout << "Cuantos registros deseas guardar?: ";
    cin >> cantidad_ent;
    cin.ignore();

    ofstream archivo_arch("notas.txt");
    if (!archivo_arch) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string nombres_txt, a_paterno_txt, a_materno_txt;
    int edad_ent;
    double nota_dec;

    // Escribimos la cabecera alineada en notas.txt
    archivo_arch << left << setw(15) << "Nombres"
            << left << setw(15) << "A. paterno"
            << left << setw(15) << "A. Materno"
            << left << setw(8)  << "Edad"
            << left << setw(8)  << "Nota" << endl;
    archivo_arch << "-------------------------------------------------------------" << endl;

    for (int i = 1; i <= cantidad_ent; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        cout << "Nombres: ";
        getline(cin, nombres_txt);
        cout << "A. paterno: ";
        getline(cin, a_paterno_txt);
        cout << "A. Materno: ";
        getline(cin, a_materno_txt);
        cout << "Edad: ";
        cin >> edad_ent;
        cout << "Nota: ";
        cin >> nota_dec;
        cin.ignore();

        archivo_arch << left << setw(15) << nombres_txt
                << left << setw(15) << a_paterno_txt
                << left << setw(15) << a_materno_txt
                << left << setw(8)  << edad_ent
                << left << setw(8)  << nota_dec << endl;
    }

    archivo_arch.close();

    // Leer e imprimir en consola tal como quedo guardado en notas.txt
    ifstream lectura_arch("notas.txt");
    if (!lectura_arch) {
        cout << "No se pudo abrir el archivo" << endl;
        return 1;
    }

    string linea_txt;
    cout << "\n--- Contenido guardado en notas.txt ---\n" << endl;
    while (getline(lectura_arch, linea_txt)) {
        cout << linea_txt << endl;
    }

    lectura_arch.close();
    return 0;
}