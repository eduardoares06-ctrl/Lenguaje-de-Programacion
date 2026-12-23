#include <iostream>
using namespace std;

int calcularF(int n_ent);

int main()
{
    cout << "SERIE FIBONACCI" << endl;
	calcularF(10);
    cout << "La serie Fibonacci de los primeros 10 numeros es: " << endl;
    
    return 0;
}

int calcularF(int n_ent)
{
    int a_ent = 0, b_ent = 1, c_ent;
    for (int i = 1; i <= n_ent; i++){
        cout << a_ent << " ";
        c_ent = a_ent + b_ent;
        a_ent = b_ent;
        b_ent = c_ent;
    }
    return 0;
}