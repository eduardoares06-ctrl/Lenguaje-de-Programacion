#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;

// Función auxiliar para imprimir el arreglo de forma bonita
string vectorToString(const vector<int>& v_arr) {
    string s_txt = "[ ";
    for (size_t i = 0; i < v_arr.size(); ++i) {
        s_txt += to_string(v_arr[i]);
        if (i < v_arr.size() - 1) s_txt += ", ";
    }
    s_txt += " ]";
    return s_txt;
}

// Función que ejecuta el método de la burbuja con bandera y muestra la tabla
void ejecutarBurbuja(vector<int> notas_arr, string nombre_escenario_txt) {
    int n_ent = notas_arr.size();
    bool hubo_cambio_log;
    int comparaciones_totales_ent = 0;
    int intercambios_totales_ent = 0;
    int pasadas_ent = 0;

    cout << "\n================================================================" << endl;
    cout << "  ESCENARIO: " << nombre_escenario_txt << endl;
    cout << "  Arreglo Inicial: " << vectorToString(notas_arr) << endl;
    cout << "================================================================" << endl;

    for (int i = 0; i < n_ent - 1; i++) {
        hubo_cambio_log = false;
        pasadas_ent++;
        
        // Imprimir cabecera de la pasada
        cout << "\n--- PASADA " << pasadas_ent << " (i = " << i << ") ---" << endl;
        cout << "| J | Comparacion | ¿Cambio? | Arreglo Resultante                 | Interc. Acum. |" << endl;
        cout << "|---|-------------|----------|------------------------------------|---------------|" << endl;

        for (int j = 0; j < n_ent - 1 - i; j++) {
            comparaciones_totales_ent++;
            bool cambio_en_esta_comparacion_log = false;
            string texto_comparacion_txt = to_string(notas_arr[j]) + " vs " + to_string(notas_arr[j+1]);
            
            // Condición: Ordenar de MAYOR a MENOR
            if (notas_arr[j] < notas_arr[j + 1]) {
                // Intercambio
                int temp_ent = notas_arr[j];
                notas_arr[j] = notas_arr[j + 1];
                notas_arr[j + 1] = temp_ent;
                hubo_cambio_log = true;
                cambio_en_esta_comparacion_log = true;
                intercambios_totales_ent++;
            }

            // Imprimir fila de la tabla
            cout << "| " << j << " | " << setw(11) << left << texto_comparacion_txt 
                 << " | " << (cambio_en_esta_comparacion_log ? "   SI   " : "   NO   ") 
                 << " | " << setw(34) << left << vectorToString(notas_arr) 
                 << " | " << setw(13) << left << intercambios_totales_ent << " |" << endl;
        }

        cout << "-------------------------------------------------------------------------------------------------" << endl;
        cout << "  Fin de Pasada " << pasadas_ent << ". Arreglo: " << vectorToString(notas_arr) << endl;

        // Verificación de la bandera
        if (!hubo_cambio_log) {
            cout << "  [!] BANDERA: No hubo cambios en esta pasada. El arreglo ya esta ordenado." << endl;
            cout << "  [!] El algoritmo se DETIENE aqui para ahorrar trabajo." << endl;
            break;
        } else {
            cout << "  [>] BANDERA: Hubo cambios. Continuamos a la siguiente pasada." << endl;
        }
    }

    // --- CÁLCULOS FINALES ---
    double suma_dec = 0;
    int aprobados_ent = 0;
    for (int nota_ent : notas_arr) {
        suma_dec += nota_ent;
        if (nota_ent >= 11) aprobados_ent++;
    }
    double promedio_dec = suma_dec / n_ent;

    // --- MOSTRAR RESULTADOS ---
    cout << "\n================= RESULTADOS DEL RANKING =================" << endl;
    cout << " Ranking Final (Mayor a Menor): " << vectorToString(notas_arr) << endl;
    cout << " Promedio del salon: " << fixed << setprecision(2) << promedio_dec << endl;
    cout << " Cantidad de aprobados (>= 11): " << aprobados_ent << endl;
    cout << "\n================= METRICAS DE TRABAJO ====================" << endl;
    cout << " Comparaciones totales: " << comparaciones_totales_ent << endl;
    cout << " Intercambios totales : " << intercambios_totales_ent << endl;
    cout << " Pasadas realizadas   : " << pasadas_ent << endl;
    cout << "==========================================================\n" << endl;
}

int main() {
    // ESCENARIO 1: Caso Base (Desordenado)
    vector<int> notas_base_arr = {12, 17, 9, 15, 20, 11, 14, 8};
    ejecutarBurbuja(notas_base_arr, "CASO BASE (Desordenado)");

    // ESCENARIO 2: Mejor Caso (Ya ordenado de mayor a menor)
    vector<int> notas_mejor_caso_arr = {20, 17, 15, 14, 12, 11, 9, 8};
    ejecutarBurbuja(notas_mejor_caso_arr, "MEJOR CASO (Ya ordenado)");

    // ESCENARIO 3: Peor Caso (Ordenado al revés: de menor a mayor)
    vector<int> notas_peor_caso_arr = {8, 9, 11, 12, 14, 15, 17, 20};
    ejecutarBurbuja(notas_peor_caso_arr, "PEOR CASO (Al revés)");

    return 0;
}