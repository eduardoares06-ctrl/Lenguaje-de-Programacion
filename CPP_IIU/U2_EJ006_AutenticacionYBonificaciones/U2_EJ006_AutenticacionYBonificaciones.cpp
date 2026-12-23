#include <iostream>
#include <iomanip>
using namespace std;

float obtenerPorcentaje(int antiguedad_ent) {
    if (antiguedad_ent >= 10) return 0.15;
    if (antiguedad_ent >= 5)  return 0.10;
    if (antiguedad_ent >= 1)  return 0.05;
    return 0.0;
}

int main() {
    float sueldo_base_dec, pct_dec, bono_dec;
    int antiguedad_ent;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> sueldo_base_dec;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> antiguedad_ent;

    pct_dec = obtenerPorcentaje(antiguedad_ent);
    bono_dec = sueldo_base_dec * pct_dec;

    cout << fixed << setprecision(2) << endl;
    cout << "Sueldo base: S/ " << sueldo_base_dec << endl;
    cout << "Bono asignado (" << (pct_dec * 100) << "%): S/ " << bono_dec << endl;
    cout << "Sueldo neto a cobrar: S/ " << sueldo_base_dec + bono_dec << endl;

    return 0;
}