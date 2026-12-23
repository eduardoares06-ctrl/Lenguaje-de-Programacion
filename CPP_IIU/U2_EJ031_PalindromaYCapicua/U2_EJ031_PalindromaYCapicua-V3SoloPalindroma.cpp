#include <iostream>
#include <string>

using namespace std;

int main() {
    string frase_txt, limpia_txt = "", invertida_txt = "";
    cout << "Escriba una frase: ";
    getline(cin, frase_txt);

    for (int i = 0; i < frase_txt.length(); i++) {
        if (frase_txt[i] != ' ') {
            limpia_txt += tolower(frase_txt[i]);
        }
    }

    for (int i = limpia_txt.length() - 1; i >= 0; i--) {
        invertida_txt += limpia_txt[i];
    }

    if (limpia_txt == invertida_txt) {
        cout << "Es palindroma" << endl;
    } else {
        cout << "No es palindroma" << endl;
    }

    return 0;
}