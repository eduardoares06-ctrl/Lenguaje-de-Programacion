// [CORREGIDO] faltaba la llave final '}' del main (programa incompleto)
#include<iostream>
using namespace std;

int suma(int n_ent){
	if (n_ent == 0)                
		return 0;
	else
		return suma(n_ent-1) + n_ent;  
}

int main ()
{
	int n_ent;
	
	cout << "Ingrese un numero n: " << endl;
	cin >> n_ent;
	
	cout << "La suma de 1 a " << n_ent << " es : " << suma(n_ent) << endl;
	return 0;
}
