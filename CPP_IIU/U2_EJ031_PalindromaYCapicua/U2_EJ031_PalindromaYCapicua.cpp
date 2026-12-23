#include <iostream>
#include <string>
#include <vector>
#include <cctype>
#include <algorithm>

using namespace std;

bool esPalindromoTexto(const string& texto_txt) {
    string limpio_txt;

    for (unsigned char c_obj : texto_txt) {
        if (isalnum(c_obj)) {
            limpio_txt += static_cast<char>(tolower(c_obj));
        }
    }

    string invertido_txt = limpio_txt;
    reverse(invertido_txt.begin(), invertido_txt.end());

    return !limpio_txt.empty() && limpio_txt == invertido_txt;
}

bool esNumeroCapicua(const string& digitos_txt) {
    if (digitos_txt.empty()) return false;
    string inv_txt = digitos_txt;
    reverse(inv_txt.begin(), inv_txt.end());
    return digitos_txt == inv_txt;
}

vector<string> obtenerCapicuas(const string& texto_txt) {
    vector<string> capicuas_arr;
    string actual_txt;

    for (unsigned char c_obj : texto_txt) {
        if (isdigit(c_obj)) {
            actual_txt += static_cast<char>(c_obj);
        } else {
            if (!actual_txt.empty()) {
                if (esNumeroCapicua(actual_txt)) {
                    capicuas_arr.push_back(actual_txt);
                }
                actual_txt.clear();
            }
        }
    }

    // Revisar si el texto terminó con un número
    if (!actual_txt.empty() && esNumeroCapicua(actual_txt)) {
        capicuas_arr.push_back(actual_txt);
    }

    return capicuas_arr;
}

int main() {
    string texto_txt;
    cout << "Escriba un texto (puede incluir palabras y numeros): ";
    getline(cin, texto_txt);

    if (esPalindromoTexto(texto_txt)) {
        cout << "El texto completo ES un palindromo.\n";
    } else {
        cout << "El texto completo NO es un palindromo.\n";
    }

    vector<string> capicuas_arr = obtenerCapicuas(texto_txt);
    if (!capicuas_arr.empty()) {
        cout << "Numeros capicua encontrados: ";
        for (size_t i = 0; i < capicuas_arr.size(); ++i) {
            cout << capicuas_arr[i] << (i + 1 < capicuas_arr.size() ? ", " : "\n");
        }
    } else {
        cout << "No se encontraron numeros capicua.\n";
    }

    return 0;
}