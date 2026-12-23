#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>

using namespace std;

const string archivo_cte = "notas.txt";

// Lee una linea completa; si se cierra la entrada, termina el programa
string leerLinea(const string &mensaje_txt) {
    string texto_txt;
    cout << mensaje_txt;
    if (!getline(cin, texto_txt)) {
        cout << endl;
        exit(0);
    }
    return texto_txt;
}

// Pide un texto no vacio
string leerTexto(const string &mensaje_txt) {
    string texto_txt;
    do {
        texto_txt = leerLinea(mensaje_txt);
    } while (texto_txt.empty());
    return texto_txt;
}

// Pide un numero dentro de un rango
double leerNumero(const string &mensaje_txt, double minimo_dec, double maximo_dec) {
    while (true) {
        stringstream ss_arch(leerLinea(mensaje_txt));
        double valor_dec;
        char sobra_car;
        if (ss_arch >> valor_dec && !(ss_arch >> sobra_car) && valor_dec >= minimo_dec && valor_dec <= maximo_dec)
            return valor_dec;
        cout << "Dato no valido. Ingresa un valor entre "
             << minimo_dec << " y " << maximo_dec << endl;
    }
}

// Pide un numero entero dentro de un rango
int leerEntero(const string &mensaje_txt, int minimo_ent, int maximo_ent) {
    while (true) {
        double valor_dec = leerNumero(mensaje_txt, minimo_ent, maximo_ent);
        if (valor_dec == static_cast<int>(valor_dec))
            return static_cast<int>(valor_dec);
        cout << "Debe ser un numero entero" << endl;
    }
}

bool tieneDatos() {
    ifstream archivo_arch(archivo_cte);
    return archivo_arch && archivo_arch.peek() != ifstream::traits_type::eof();
}

void escribirCabecera(ofstream &archivo_arch) {
    archivo_arch << left << setw(20) << "Nombres"
            << setw(15) << "A. Paterno"
            << setw(15) << "A. Materno"
            << setw(8)  << "Edad"
            << setw(8)  << "Nota" << endl;
    archivo_arch << string(66, '-') << endl;
}

void ingresarRegistros(ofstream &archivo_arch) {
    int cantidad_ent = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= cantidad_ent; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        string nombres_txt  = leerTexto("Nombres: ");
        string a_paterno_txt = leerTexto("A. Paterno: ");
        string a_materno_txt = leerTexto("A. Materno: ");
        int edad_ent        = leerEntero("Edad: ", 1, 120);
        double nota_dec     = leerNumero("Nota (0 a 20): ", 0, 20);

        // substr recorta textos largos para no desalinear las columnas
        archivo_arch << left << setw(20) << nombres_txt.substr(0, 19)
                << setw(15) << a_paterno_txt.substr(0, 14)
                << setw(15) << a_materno_txt.substr(0, 14)
                << setw(8)  << edad_ent
                << setw(8)  << nota_dec << endl;
    }
    cout << "\nRegistros guardados en " << archivo_cte << endl;
}

// Crea el archivo desde cero
void escribirArchivo() {
    if (tieneDatos()) {
        string r_txt = leerLinea("Se borraran los registros anteriores. Continuar? (s/n): ");
        if (r_txt != "s" && r_txt != "S") {
            cout << "Operacion cancelada" << endl;
            return;
        }
    }

    ofstream archivo_arch(archivo_cte);
    if (!archivo_arch) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    escribirCabecera(archivo_arch);
    ingresarRegistros(archivo_arch);
}

// Muestra el contenido del archivo
void leerArchivo() {
    ifstream archivo_arch(archivo_cte);
    if (!archivo_arch || !tieneDatos()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }

    cout << "\n--- Contenido de " << archivo_cte << " ---\n" << endl;
    string linea_txt;
    while (getline(archivo_arch, linea_txt))
        cout << linea_txt << endl;
}

// Agrega registros al final sin borrar los anteriores
void agregarRegistros() {
    bool existe_log = tieneDatos();

    ofstream archivo_arch(archivo_cte, ios::app);
    if (!archivo_arch) {
        cout << "No se pudo abrir el archivo" << endl;
        return;
    }
    if (!existe_log)
        escribirCabecera(archivo_arch);
    ingresarRegistros(archivo_arch);
}

int main() {
    int opcion_ent;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Salir" << endl;
        opcion_ent = leerEntero("Elige una opcion: ", 1, 4);

        switch (opcion_ent) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: cout << "Hasta luego" << endl; break;
        }
    } while (opcion_ent != 4);

    return 0;
}