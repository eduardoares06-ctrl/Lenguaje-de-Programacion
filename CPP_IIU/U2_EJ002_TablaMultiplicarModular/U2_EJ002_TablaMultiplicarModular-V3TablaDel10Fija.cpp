#include <iostream>
using namespace std;

int calcularTabla(int n_ent);

int main()
{
    cout << "TABLA DE MULTIPLICAR DEL 10" << endl;
    calcularTabla(10);
    return 0;
}

int calcularTabla(int n_ent)
{
    for (int i = 1; i <= 10; i++)
    {
        cout << n_ent << " x " << i << " = " << n_ent * i << endl;
    }
    return 0;
}