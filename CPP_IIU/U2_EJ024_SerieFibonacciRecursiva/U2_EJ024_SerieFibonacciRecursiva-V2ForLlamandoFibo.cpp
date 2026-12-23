#include <iostream>

using namespace std;
	int fibo(int n_ent) {
    	if (n_ent == 0)
    		return 0;
		else if (n_ent <= 1) 
        	return n_ent;
        else
    		return fibo(n_ent - 1) + fibo(n_ent - 2);
}
int main() {
    int n_ent;

    cout << "Ingresa un numero: ";
    cin >> n_ent;
    for (int i = 0; i <= n_ent; i++) {
        cout << fibo(i);
        if (i < n_ent) 
            cout << ", ";
    }

}