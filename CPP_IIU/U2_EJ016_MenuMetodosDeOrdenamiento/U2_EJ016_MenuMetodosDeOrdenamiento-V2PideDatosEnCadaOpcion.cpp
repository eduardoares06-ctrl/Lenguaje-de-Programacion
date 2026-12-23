#include <iostream>
#include <vector>
#include <algorithm>
using namespace std;

void mostrar(vector<int> a_arr) {
    cout << "[ ";
    for (int x_ent : a_arr) cout << x_ent << " ";
    cout << "]\n";
}

void seleccion(vector<int>& a_arr) {
    int n_ent = a_arr.size();

    for (int i = 0; i < n_ent - 1; i++) {
        int m_ent = i;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = i + 1; j < n_ent; j++) {
            cout << a_arr[j] << " < " << a_arr[m_ent] << "? ";
            if (a_arr[j] < a_arr[m_ent]) {
                m_ent = j;
                cout << "Si, nuevo menor\n";
            } else cout << "No\n";
        }

        if (m_ent != i) {
            cout << "Intercambio datos[" << i << "] con datos[" << m_ent << "]\n";
            swap(a_arr[i], a_arr[m_ent]);
        }

        mostrar(a_arr);
    }
}

void burbuja(vector<int>& a_arr) {
    int n_ent = a_arr.size();

    for (int i = 0; i < n_ent - 1; i++) {
        bool cambio_log = false;
        cout << "\nPasada " << i + 1 << endl;

        for (int j = 0; j < n_ent - 1 - i; j++) {
            cout << a_arr[j] << " > " << a_arr[j + 1] << "? ";

            if (a_arr[j] > a_arr[j + 1]) {
                swap(a_arr[j], a_arr[j + 1]);
                cambio_log = true;
                cout << "Si, intercambio\n";
            } else cout << "No\n";

            mostrar(a_arr);
        }

        if (!cambio_log) break;
    }
}

void insercion(vector<int>& a_arr) {
    for (int i = 1; i < (int)a_arr.size(); i++) {
        int temp_ent = a_arr[i], j = i;

        cout << "\nPasada " << i << " (temp = " << temp_ent << ")\n";

        while (j > 0 && a_arr[j - 1] > temp_ent) {
            cout << a_arr[j - 1] << " > " << temp_ent << ", desplaza\n";
            a_arr[j] = a_arr[j - 1];
            j--;
            mostrar(a_arr);
        }

        a_arr[j] = temp_ent;
        cout << "Inserta en posicion " << j << ": ";
        mostrar(a_arr);
    }
}

void shell(vector<int>& a_arr) {
    int n_ent = a_arr.size();

    for (int gap_ent = n_ent / 2; gap_ent > 0; gap_ent /= 2) {
        cout << "\nIncremento = " << gap_ent << endl;

        for (int i = gap_ent; i < n_ent; i++) {
            int temp_ent = a_arr[i], j = i;

            cout << "\ni = " << i << " (temp = " << temp_ent << ")\n";

            while (j >= gap_ent && a_arr[j - gap_ent] > temp_ent) {
                cout << a_arr[j - gap_ent] << " > " << temp_ent << ", desplaza\n";
                a_arr[j] = a_arr[j - gap_ent];
                j -= gap_ent;
                mostrar(a_arr);
            }

            a_arr[j] = temp_ent;
            cout << "Inserta en posicion " << j << ": ";
            mostrar(a_arr);
        }
    }
}

int particion(vector<int>& a_arr, int inicio_ent, int fin_ent) {
    int pivote_ent = a_arr[fin_ent], i = inicio_ent - 1;

    cout << "\nTramo [" << inicio_ent << ".." << fin_ent
         << "], pivote = " << pivote_ent << ", i = " << i << endl;

    for (int j = inicio_ent; j < fin_ent; j++) {
        cout << "j = " << j << ": " << a_arr[j]
             << " <= " << pivote_ent << "? ";

        if (a_arr[j] <= pivote_ent) {
            i++;
            if (i != j) {
                swap(a_arr[i], a_arr[j]);
                cout << "Si, intercambio\n";
            } else cout << "Si, sin intercambio\n";
        } else cout << "No\n";

        mostrar(a_arr);
    }

    int p_ent = i + 1;
    cout << "P = i + 1 = " << p_ent << endl;

    swap(a_arr[p_ent], a_arr[fin_ent]);

    cout << "Pivote en posicion definitiva: ";
    mostrar(a_arr);

    return p_ent;
}

void quickSort(vector<int>& a_arr, int inicio_ent, int fin_ent) {
    if (inicio_ent < fin_ent) {
        int p_ent = particion(a_arr, inicio_ent, fin_ent);
        quickSort(a_arr, inicio_ent, p_ent - 1);
        quickSort(a_arr, p_ent + 1, fin_ent);
    }
}

int main() {
    int op_ent, n_ent;

    do {
        cout << "\n========== MENU DE ORDENAMIENTO ==========\n";
        cout << "1. Por seleccion\n";
        cout << "2. Burbuja\n";
        cout << "3. Por insercion\n";
        cout << "4. Por insercion con incremento (Shell)\n";
        cout << "5. Ordenamiento rapido (Quick Sort)\n";
        cout << "0. Salir\n";
        cout << "==========================================\n";
        cout << "Elija el metodo: ";
        cin >> op_ent;

        if (op_ent == 0) {
            cout << "\nPrograma finalizado.\n";
            break;
        }

        if (op_ent < 1 || op_ent > 5) {
            cout << "\nOpcion incorrecta.\n";
            continue;
        }

        cout << "\nIngrese la cantidad de elementos: ";
        cin >> n_ent;

        if (n_ent <= 0) {
            cout << "Cantidad no valida.\n";
            continue;
        }

        vector<int> a_arr(n_ent);

        cout << "\nIngrese los datos del arreglo:\n";

        for (int i = 0; i < n_ent; i++) {
            cout << "datos[" << i << "] = ";
            cin >> a_arr[i];
        }

        cout << "\nArreglo inicial: ";
        mostrar(a_arr);

        cout << "\nPRUEBA DE ESCRITORIO\n";

        switch (op_ent) {
            case 1: seleccion(a_arr); break;
            case 2: burbuja(a_arr); break;
            case 3: insercion(a_arr); break;
            case 4: shell(a_arr); break;
            case 5: quickSort(a_arr, 0, n_ent - 1); break;
        }

        cout << "\n========== RESULTADO FINAL ==========\n";
        mostrar(a_arr);

    } while (true);

    return 0;
}
