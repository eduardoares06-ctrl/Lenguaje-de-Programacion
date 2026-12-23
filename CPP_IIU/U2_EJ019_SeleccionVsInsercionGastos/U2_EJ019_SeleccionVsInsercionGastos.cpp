#include <iostream>
#include <vector>
#include <iomanip>
#include <string>

using namespace std;

// Variables globales para contar el trabajo de cada algoritmo
int comp_seleccion_ent = 0, intc_seleccion_ent = 0;
int comp_insercion_ent = 0, intc_insercion_ent = 0;

// Función auxiliar para imprimir vectores
void imprimirVector(const vector<int>& v_arr) {
    cout << "[ ";
    for (int x_ent : v_arr) cout << x_ent << " ";
    cout << "]";
}

// 1 y 4. ORDENAMIENTO POR SELECCIÓN (Mayor a Menor) + Métricas
vector<int> ordenamientoSeleccion(vector<int> gastos_arr) {
    int n_ent = gastos_arr.size();
    comp_seleccion_ent = 0; 
    intc_seleccion_ent = 0;

    cout << "\n--- ORDENAMIENTO POR SELECCION ---" << endl;
    for (int i = 0; i < n_ent - 1; i++) {
        int max_idx_ent = i; // Suponemos que el actual es el máximo
        for (int j = i + 1; j < n_ent; j++) {
            comp_seleccion_ent++;
            if (gastos_arr[j] > gastos_arr[max_idx_ent]) { // Buscamos el mayor
                max_idx_ent = j;
            }
        }
        if (max_idx_ent != i) {
            swap(gastos_arr[i], gastos_arr[max_idx_ent]);
            intc_seleccion_ent++;
            cout << "  Pasada " << i+1 << ": Intercambio -> ";
            imprimirVector(gastos_arr);
            cout << endl;
        } else {
            cout << "  Pasada " << i+1 << ": Sin intercambio -> ";
            imprimirVector(gastos_arr);
            cout << endl;
        }
    }
    return gastos_arr;
}

// 4. ORDENAMIENTO POR INSERCIÓN (Mayor a Menor) + Métricas (Para comparar)
void ordenamientoInsercion(vector<int> gastos_arr) {
    int n_ent = gastos_arr.size();
    comp_insercion_ent = 0; 
    intc_insercion_ent = 0;
    
    for (int i = 1; i < n_ent; i++) {
        int key_ent = gastos_arr[i];
        int j = i - 1;
        comp_insercion_ent++; // Comparación inicial del while
        while (j >= 0 && gastos_arr[j] < key_ent) {
            gastos_arr[j + 1] = gastos_arr[j];
            j--;
            intc_insercion_ent++;
            if (j >= 0) comp_insercion_ent++; // Siguiente comparación
        }
        gastos_arr[j + 1] = key_ent;
    }
}

// Función principal para procesar un escenario
void procesarEscenario(vector<int> gastos_originales_arr, string nombre_escenario_txt) {
    cout << "\n=======================================================" << endl;
    cout << "  ESCENARIO: " << nombre_escenario_txt << endl;
    cout << "  Gastos Originales: "; imprimirVector(gastos_originales_arr); cout << endl;
    cout << "=======================================================" << endl;

    vector<string> dias_arr = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};
    
    // 3. Búsqueda Secuencial del gasto más alto en la lista ORIGINAL
    int max_gasto_ent = gastos_originales_arr[0];
    int pos_max_ent = 0;
    for (int i = 1; i < gastos_originales_arr.size(); i++) {
        if (gastos_originales_arr[i] > max_gasto_ent) {
            max_gasto_ent = gastos_originales_arr[i];
            pos_max_ent = i;
        }
    }
    cout << "-> Busqueda Secuencial: El gasto mas alto fue " << max_gasto_ent << " el dia " << dias_arr[pos_max_ent] << endl;

    // 1. Ordenamiento por Selección
    vector<int> gastos_ordenados_arr = ordenamientoSeleccion(gastos_originales_arr);
    
    cout << "\nRanking de Gastos (Mayor a Menor): "; imprimirVector(gastos_ordenados_arr); cout << endl;

    // 2. Total, Promedio y días por encima del promedio
    double total_dec = 0;
    for (int g_ent : gastos_originales_arr) total_dec += g_ent;
    double promedio_dec = total_dec / gastos_originales_arr.size();
    
    int dias_por_encima_ent = 0;
    for (int g_ent : gastos_originales_arr) {
        if (g_ent > promedio_dec) dias_por_encima_ent++;
    }

    cout << "\n--- CALCULOS ---" << endl;
    cout << "  Total gastado: S/ " << total_dec << endl;
    cout << "  Promedio diario: S/ " << fixed << setprecision(2) << promedio_dec << endl;
    cout << "  Dias por encima del promedio: " << dias_por_encima_ent << endl;

    // 4. Comparación de métricas
    ordenamientoInsercion(gastos_originales_arr); // Solo ejecutamos para obtener sus contadores

    cout << "\n--- COMPARACION DE METRICAS ---" << endl;
    cout << "  SELECCION -> Comparaciones: " << comp_seleccion_ent << " | Intercambios: " << intc_seleccion_ent << endl;
    cout << "  INSERCION -> Comparaciones: " << comp_insercion_ent << " | Intercambios: " << intc_insercion_ent << endl;
    if (comp_seleccion_ent < comp_insercion_ent) cout << "  * Seleccion hizo menos comparaciones en este escenario." << endl;
    else cout << "  * Insercion hizo menos comparaciones en este escenario." << endl;
}

int main() {
    // Escenario Original
    vector<int> gastos_arr = {12, 5, 20, 8, 15, 3, 10};
    procesarEscenario(gastos_arr, "CASO BASE (Desordenado)");

    // Escenario Extra 1: Ya ordenado (Mayor a menor)
    vector<int> gastos_ordenados_arr = {20, 15, 12, 10, 8, 5, 3};
    procesarEscenario(gastos_ordenados_arr, "ESCENARIO EXTRA 1 (Ya ordenado)");

    // Escenario Extra 2: Invertido (Menor a mayor)
    vector<int> gastos_invertidos_arr = {3, 5, 8, 10, 12, 15, 20};
    procesarEscenario(gastos_invertidos_arr, "ESCENARIO EXTRA 2 (Invertido)");

    return 0;
}