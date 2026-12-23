#include<iostream>
using namespace std;

int fibo(int n_ent) {
    if (n_ent <= 1) return n_ent;
    return fibo(n_ent - 1) + fibo(n_ent - 2);
}

void imp(int n_ent, int i = 0) {
    if (i > n_ent) return;
    cout << fibo(i) << " ";
    imp(n_ent, i + 1);
}
 
int main() {
    int numero_ent = 10;
    imp(numero_ent);
    return 0;
}