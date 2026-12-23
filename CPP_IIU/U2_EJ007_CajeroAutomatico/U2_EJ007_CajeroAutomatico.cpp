#include <iostream>
#include <iomanip>

using namespace std;

void retiro(float & saldo_obj) {
    float monto_dec;
	cout << "CAJERO UTOMATICO" << endl;
    cout << "Ingrese el monto a retirar: S/ ";
    cin >> monto_dec;
    
    if (monto_dec <= 0) {
        cout << "Error: El monto debe ser mayor a 0.\n";
    } else if (monto_dec > saldo_obj) {
        cout << "Error: Fondos insuficientes. Saldo disponible: S/ " << saldo_obj << "\n";
    } else {
        saldo_obj -= monto_dec;
        cout << "Retiro exitoso. Nuevo saldo: S/ " << saldo_obj << "\n";
    }
}
int main() {
	float saldo_dec = 2000.00f;
	int opcion_ent;
    cout << fixed << setprecision(2);
	cout << "CAJERO AUTOMATICO" << endl;
    while (true) {
        cout << "\n[1] Consultar saldo\n[2] Retirar dinero\n[3] Salir\nElija una opcion: ";
        cin >> opcion_ent;
        if (opcion_ent == 1)
            cout << "Su saldo actual es: S/ " << saldo_dec << "\n";
        else if (opcion_ent == 2) 
            retiro(saldo_dec);
        else if (opcion_ent == 3) 
            cout << "Hasta luego!\n";
            break;
    }
    return 0;
}