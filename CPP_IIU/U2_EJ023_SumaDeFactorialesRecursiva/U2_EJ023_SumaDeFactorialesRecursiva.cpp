#include<iostream>
using namespace std;

int factorial(int n_ent){
	if (n_ent == 0)
		return 1;
	else
		return factorial(n_ent-1) * n_ent;
}

int suma(int n_ent){
	if (n_ent == 0)                     
		return 0;
	else
		return factorial(n_ent) + suma(n_ent-1);   
}

int main ()
{
	int n_ent;
	
	cout << "Ingrese un numero n: " << endl;
	cin >> n_ent;
	
	cout << "La suma de 1! + ... + " << n_ent << "! es : " << suma(n_ent) << endl;
	
	return 0;
}