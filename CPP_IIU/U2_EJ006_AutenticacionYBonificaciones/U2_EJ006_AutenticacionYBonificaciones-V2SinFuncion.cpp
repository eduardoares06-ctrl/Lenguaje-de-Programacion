// [CORREGIDO] variable 'porcentaje' no existe, se usa 'pct' (no compilaba)
#include <iostream>
#include <iomanip>

using namespace std;

int main() {
    float sueldo_base_dec, bono_dec, sueldo_neto_dec, pct_dec = 0.0;
    int antiguedad_ent;

    cout << "MODULO DE AUTENTICACION Y CALCULO DE BONIFICACIONES" << endl;
    cout << "Ingrese el sueldo base del empleado: S/ ";
    cin >> sueldo_base_dec;
    cout << "Ingrese los anos de antiguedad del empleado: ";
    cin >> antiguedad_ent;

    if (antiguedad_ent >= 10) 
        pct_dec = 0.15;
    else if (antiguedad_ent >= 5)  
        pct_dec = 0.10;
    else if (antiguedad_ent >= 1) 
        pct_dec = 0.05;
    else 
        pct_dec = 0.0;

    bono_dec = sueldo_base_dec * pct_dec;
    sueldo_neto_dec = sueldo_base_dec + bono_dec;
    
    cout << fixed << setprecision(2);
    cout << endl;
    cout << "Sueldo base: S/ " << sueldo_base_dec << endl;
    cout << "Bono asignado (" << (pct_dec * 100) << "%): S/ " << bono_dec << endl;
    cout << "Sueldo neto a cobrar: S/ " << sueldo_neto_dec << endl;

    return 0;
}