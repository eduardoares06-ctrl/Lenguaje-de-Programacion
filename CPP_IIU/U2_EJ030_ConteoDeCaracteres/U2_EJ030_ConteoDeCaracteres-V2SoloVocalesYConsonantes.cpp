#include <iostream>

using namespace std;

int main()
{
    cout<<"Hello World"<<endl;
    string texto_txt;
    cout<<"Escriba una frase: "<<endl;
    getline(cin,texto_txt);
    int vocales_ent=0, conosonantes_ent=0, digitos_ent=0, espaios_ent=0;
    for(char c_car : texto_txt){
        char m_car=tolower(c_car);
        if(isalpha(c_car)){
            if( m_car=='a' || m_car=='e' || m_car=='i' || m_car=='o' || m_car=='u')
                vocales_ent++;
            else
                conosonantes_ent++;
        }
    }
    cout<<"Vocales "<<vocales_ent<<endl;
    cout<<"Conosonantes "<<conosonantes_ent<<endl;

    return 0;
}