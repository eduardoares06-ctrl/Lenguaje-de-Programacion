#include <iostream>

void imprimirNumeros(int inicio_ent, int fin_ent); // Declaración de prototipo

int main() {
    imprimirNumeros(1, 10);
    return 0; //falta
}

// ImprimirNumeros (int inicio, int fin)
void imprimirNumeros(int inicio_ent, int fin_ent) { //funcion
    for (int i = inicio_ent; i <= fin_ent; ++i) {
        std::cout << i << " ";
    }
    std::cout << std::endl;
}