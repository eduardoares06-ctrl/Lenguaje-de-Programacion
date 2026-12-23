#include <iomanip>
#include <iostream>
#include <sstream>
#include <string>

using namespace std;

int S(int n_ent) {
    if (n_ent < 10) {
        return n_ent;
    }
    return S(S(n_ent / 10) + (n_ent % 10));
}

int trazaS(int n_ent, int &paso_obj, const string &origen_suma_txt = "") {
    int paso_actual_ent = ++paso_obj;

    string llamada_txt = "S(" + to_string(n_ent) + ")";
    if (!origen_suma_txt.empty()) {
        llamada_txt += " <- " + origen_suma_txt;
    }

    if (n_ent < 10) {
        string que_hace_txt = "Devuelve " + to_string(n_ent);
        cout << left
             << setw(6) << paso_actual_ent
             << setw(20) << llamada_txt
             << setw(10) << "Si"
             << setw(8) << "-"
             << setw(8) << "-"
             << setw(52) << que_hace_txt
             << n_ent << "\n";
        return n_ent;
    }

    int cociente_ent = n_ent / 10;
    int residuo_ent = n_ent % 10;

    ostringstream desc_arch;
    desc_arch << "S(S(" << cociente_ent << ") + " << residuo_ent
         << ") -> primero se resuelve lo de adentro: S(" << cociente_ent << ")";

    cout << left
         << setw(6) << paso_actual_ent
         << setw(20) << llamada_txt
         << setw(10) << "No"
         << setw(8) << cociente_ent
         << setw(8) << residuo_ent
         << setw(52) << desc_arch.str()
         << "Esperar\n";

    int val_interno_ent = trazaS(cociente_ent, paso_obj, "");

    int suma_ent = val_interno_ent + residuo_ent;
    string etiqueta_txt = to_string(val_interno_ent) + " + " + to_string(residuo_ent);
    return trazaS(suma_ent, paso_obj, etiqueta_txt);
}

int main() {
    int n_ent;
    cout << "Ingresa un numero entero positivo: ";
    if (!(cin >> n_ent) || n_ent < 0) {
        cout << "Entrada invalida.\n";
        return 1;
    }

    cout << "\nPRUEBA DE ESCRITORIO\n";
    cout << left
         << setw(6) << "Paso"
         << setw(20) << "Llamada"
         << setw(10) << "n < 10?"
         << setw(8) << "n / 10"
         << setw(8) << "n % 10"
         << setw(52) << "Que hace?"
         << "Resultado\n";

    int paso_ent = 0;
    int resultado_ent = trazaS(n_ent, paso_ent);

    cout << "Resultado final de S(" << n_ent << ") = " << resultado_ent << " (Pasos: " << paso_ent << ")\n";

    return 0;
}