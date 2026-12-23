#include <iostream>
#include <vector>
using namespace std;

// ---------- Utilidades ----------
void mostrar(const vector<int> &v_arr) {
    cout << "[";
    for (size_t k = 0; k < v_arr.size(); k++) {
        cout << v_arr[k];
        if (k + 1 < v_arr.size()) cout << ", ";
    }
    cout << "]";
}

void intercambiar(int &a_obj, int &b_obj) {
    int aux_ent = a_obj;
    a_obj = b_obj;
    b_obj = aux_ent;
}

vector<int> ingresarDatos() {
    int n_ent;
    do {
        cout << "Cantidad de valores (minimo 2): ";
        cin >> n_ent;
    } while (n_ent < 2);
    vector<int> v_arr(n_ent);
    for (int i = 0; i < n_ent; i++) {
        cout << "  Valor [" << i << "]: ";
        cin >> v_arr[i];
    }
    return v_arr;
}

// ---------- 1. Seleccion ----------
void seleccion(vector<int> d_arr) {
    int n_ent = d_arr.size();
    cout << "\n=== ORDENAMIENTO POR SELECCION ===\n";
    cout << "Arreglo inicial: "; mostrar(d_arr); cout << endl;
    for (int i = 0; i < n_ent - 1; i++) {
        int menor_ent = i;
        cout << "\nPasada " << i + 1 << ": posicion i = " << i
             << ", menor = datos[" << menor_ent << "] = " << d_arr[menor_ent] << endl;
        for (int j = i + 1; j < n_ent; j++) {
            cout << "   j = " << j << " : " << d_arr[j] << " < " << d_arr[menor_ent] << "? ";
            if (d_arr[j] < d_arr[menor_ent]) {
                menor_ent = j;
                cout << "Si -> nuevo menor en posicion " << menor_ent << endl;
            } else {
                cout << "No" << endl;
            }
        }
        if (menor_ent != i) {
            cout << "   Intercambio datos[" << i << "] <-> datos[" << menor_ent << "]: "
                 << d_arr[i] << " <-> " << d_arr[menor_ent] << endl;
            intercambiar(d_arr[i], d_arr[menor_ent]);
        } else {
            cout << "   El menor ya esta en su posicion, sin intercambio" << endl;
        }
        cout << "   Resultado: "; mostrar(d_arr); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(d_arr); cout << endl;
}

// ---------- 2. Burbuja ----------
void burbuja(vector<int> d_arr) {
    int n_ent = d_arr.size();
    cout << "\n=== ORDENAMIENTO BURBUJA ===\n";
    cout << "Arreglo inicial: "; mostrar(d_arr); cout << endl;
    for (int pasada_ent = 1; pasada_ent < n_ent; pasada_ent++) {
        cout << "\nPasada " << pasada_ent << ":" << endl;
        bool hubo_cambio_log = false;
        for (int j = 0; j < n_ent - pasada_ent; j++) {
            cout << "   j = " << j << " : " << d_arr[j] << " > " << d_arr[j + 1] << "? ";
            if (d_arr[j] > d_arr[j + 1]) {
                cout << "Si -> intercambio datos[" << j << "] <-> datos[" << j + 1 << "]" << endl;
                intercambiar(d_arr[j], d_arr[j + 1]);
                hubo_cambio_log = true;
            } else {
                cout << "No" << endl;
            }
        }
        cout << "   Resultado: "; mostrar(d_arr); cout << endl;
        if (!hubo_cambio_log) {
            cout << "   No hubo intercambios, el arreglo ya esta ordenado." << endl;
            break;
        }
    }
    cout << "\nArreglo ordenado: "; mostrar(d_arr); cout << endl;
}

// ---------- 3. Insercion ----------
void insercion(vector<int> d_arr) {
    int n_ent = d_arr.size();
    cout << "\n=== ORDENAMIENTO POR INSERCION ===\n";
    cout << "Arreglo inicial: "; mostrar(d_arr); cout << endl;
    for (int i = 1; i < n_ent; i++) {
        int clave_ent = d_arr[i];
        int j = i - 1;
        cout << "\nPasada " << i << ": clave = datos[" << i << "] = " << clave_ent << endl;
        while (j >= 0) {
            cout << "   j = " << j << " : " << d_arr[j] << " > " << clave_ent << "? ";
            if (d_arr[j] > clave_ent) {
                cout << "Si -> desplazo " << d_arr[j] << " a la posicion " << j + 1 << endl;
                d_arr[j + 1] = d_arr[j];
                j--;
            } else {
                cout << "No" << endl;
                break;
            }
        }
        d_arr[j + 1] = clave_ent;
        cout << "   Inserto " << clave_ent << " en la posicion " << j + 1 << endl;
        cout << "   Resultado: "; mostrar(d_arr); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(d_arr); cout << endl;
}

// ---------- 4. Insercion con incremento (Shell) ----------
void insercionIncremento(vector<int> d_arr) {
    int n_ent = d_arr.size();
    cout << "\n=== ORDENAMIENTO POR INSERCION CON INCREMENTO (SHELL) ===\n";
    cout << "Arreglo inicial: "; mostrar(d_arr); cout << endl;
    int ronda_ent = 0;
    for (int inc_ent = n_ent / 2; inc_ent > 0; inc_ent /= 2) {
        ronda_ent++;
        cout << "\n--- Ronda " << ronda_ent << ": incremento = " << inc_ent << " ---" << endl;
        for (int i = inc_ent; i < n_ent; i++) {
            int clave_ent = d_arr[i];
            int j = i;
            cout << "  i = " << i << ": clave = " << clave_ent << endl;
            while (j >= inc_ent) {
                cout << "     comparo datos[" << j - inc_ent << "] = " << d_arr[j - inc_ent]
                     << " > " << clave_ent << "? ";
                if (d_arr[j - inc_ent] > clave_ent) {
                    cout << "Si -> desplazo " << d_arr[j - inc_ent] << " a la posicion " << j << endl;
                    d_arr[j] = d_arr[j - inc_ent];
                    j -= inc_ent;
                } else {
                    cout << "No" << endl;
                    break;
                }
            }
            d_arr[j] = clave_ent;
            cout << "     Inserto " << clave_ent << " en la posicion " << j << " -> ";
            mostrar(d_arr); cout << endl;
        }
        cout << "  Resultado de la ronda: "; mostrar(d_arr); cout << endl;
    }
    cout << "\nArreglo ordenado: "; mostrar(d_arr); cout << endl;
}

// ---------- 5. Quick sort ----------
int contador_particion_ent = 0;

int particion(vector<int> &d_arr, int inicio_ent, int fin_ent) {
    contador_particion_ent++;
    int pivote_ent = d_arr[fin_ent];
    int i = inicio_ent - 1;
    cout << "\nParticion " << contador_particion_ent << ": tramo [" << inicio_ent << ".." << fin_ent
         << "], pivote = " << pivote_ent << ", i = " << i << endl;
    for (int j = inicio_ent; j < fin_ent; j++) {
        cout << "   j = " << j << " : " << d_arr[j] << " <= " << pivote_ent << "? ";
        if (d_arr[j] <= pivote_ent) {
            i++;
            intercambiar(d_arr[i], d_arr[j]);
            cout << "Si -> i = " << i << ", intercambio datos[" << i << "] <-> datos[" << j << "]" << endl;
        } else {
            cout << "No" << endl;
        }
    }
    int p_ent = i + 1;
    cout << "\n   P = i + 1 => P = " << i << "+1 = " << p_ent
         << ", intercambio datos[" << p_ent << "] <-> datos[" << fin_ent << "]" << endl;
    cout << "   " << d_arr[p_ent] << " <-> " << d_arr[fin_ent] << endl;
    intercambiar(d_arr[p_ent], d_arr[fin_ent]);
    cout << "   Resultado: "; mostrar(d_arr); cout << endl;
    return p_ent;
}

void quickSort(vector<int> &d_arr, int inicio_ent, int fin_ent) {
    if (inicio_ent < fin_ent) {
        int p_ent = particion(d_arr, inicio_ent, fin_ent);
        quickSort(d_arr, inicio_ent, p_ent - 1);
        quickSort(d_arr, p_ent + 1, fin_ent);
    }
}

void quick(vector<int> d_arr) {
    cout << "\n=== ORDENAMIENTO RAPIDO (QUICK SORT) ===\n";
    cout << "Arreglo inicial: "; mostrar(d_arr); cout << endl;
    contador_particion_ent = 0;
    quickSort(d_arr, 0, d_arr.size() - 1);
    cout << "\nArreglo ordenado: "; mostrar(d_arr); cout << endl;
}

// ---------- Menu ----------
int main() {
    vector<int> datos_arr = ingresarDatos();
    int op_ent;
    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "Datos actuales: "; mostrar(datos_arr); cout << endl;
        cout << "1. Ordenamiento por seleccion\n";
        cout << "2. Ordenamiento burbuja\n";
        cout << "3. Ordenamiento por insercion\n";
        cout << "4. Ordenamiento por insercion con incremento\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "6. Ingresar nuevos valores\n";
        cout << "0. Salir\n";
        cout << "Elija una opcion: ";
        cin >> op_ent;
        switch (op_ent) {
            case 1: seleccion(datos_arr); break;
            case 2: burbuja(datos_arr); break;
            case 3: insercion(datos_arr); break;
            case 4: insercionIncremento(datos_arr); break;
            case 5: quick(datos_arr); break;
            case 6: datos_arr = ingresarDatos(); break;
            case 0: cout << "Fin del programa." << endl; break;
            default: cout << "Opcion no valida." << endl;
        }
    } while (op_ent != 0);
    return 0;
}