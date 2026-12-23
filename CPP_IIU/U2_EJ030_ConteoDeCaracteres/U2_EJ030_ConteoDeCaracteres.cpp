#include <iostream>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;
    string texto_txt;
    cout << "Escriba una frase:";
    getline(cin,texto_txt);
    int vocales_ent=0, consonantes_ent=0,digitos_ent=0, espacios_ent=0;
    for(char c_car : texto_txt){
        char m_car = tolower(c_car);
        if(isalpha(c_car)){
            if(m_car == 'a' || m_car == 'e' || m_car == 'i' || m_car == 'o' || m_car == 'u')
                vocales_ent++;
            else
                consonantes_ent++;
        }else if (isdigit(c_car)){
        	digitos_ent++;
		}else if (isspace(c_car)){
			espacios_ent++;
		}
    }
    cout << "Vocales: " << vocales_ent << endl;
    cout << "Consonantes: " << consonantes_ent << endl;
    cout << "Digitos: " << digitos_ent << endl;
    cout << "espacios: " << espacios_ent << endl;
    return 0;
}