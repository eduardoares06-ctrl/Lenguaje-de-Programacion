#include<iostream>
using namespace std;

int factorial(int n_ent){    
	if (n_ent == 0)
		return 1;
	else
		return factorial(n_ent-1)*n_ent;
}

int main ()
{
	int n_ent;
	
	cout << "Ingrese un numero entero y positivo n: " << endl;   
	cin >> n_ent;
	
	cout << "El factorial de " << n_ent << " es : " << factorial(n_ent) << endl;  
	return 0;                  
}
