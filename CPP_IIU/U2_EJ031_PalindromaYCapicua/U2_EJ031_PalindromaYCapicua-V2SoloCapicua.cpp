#include <iostream>
#include <string>

using namespace std;

int main() {
    string numero_txt, limpia_txt = "", invertida_txt = "";
    cout << "Escriba un numero: ";
    getline(cin, numero_txt);

    for (int i = 0; i < numero_txt.length(); i++) {
        if (numero_txt[i] != ' ') {
            limpia_txt += numero_txt[i];
        }
    }

    for (int i = limpia_txt.length() - 1; i >= 0; i--) {
        invertida_txt += limpia_txt[i];
    }

    if (limpia_txt == invertida_txt && limpia_txt != "") {
        cout << "Es capicua" << endl;
    } else {
        cout << "No es capicua" << endl;
    }

    return 0;
}