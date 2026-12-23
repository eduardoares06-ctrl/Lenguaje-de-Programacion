#include <iostream>

using namespace std;

int main()
{
    cout << "Hello world!" << endl;

    char saludo_arr[5]={'H','o','l','a','\0'};
    char saludo2_arr[]="Hola";
    cout << saludo_arr << endl;
    cout << saludo2_arr<< endl;
    cout << "Tamanio en memoria" << sizeof(saludo2_arr) << endl;

    for(int i=0; saludo2_arr[i]!='\0'; i++)
        cout << "Casilla " << i << " : " << saludo2_arr[i]<<endl;

    return 0;
}