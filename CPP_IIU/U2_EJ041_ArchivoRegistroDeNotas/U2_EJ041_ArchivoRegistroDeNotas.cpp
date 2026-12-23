#include <iostream>
#include <fstream>
#include <string>
#include <iomanip>
#include <sstream>
#include <cstdlib>
#include <cstdio>
#include <cctype>
#include <vector>

using namespace std;

const string archivo_cte = "notas.txt";
const double nota_aprobatoria_cte = 10.5;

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

// Pide los datos de un alumno y devuelve la fila con formato
string pedirRegistro() {
    string nombres_txt  = leerTexto("Nombres: ");
    string a_paterno_txt = leerTexto("A. Paterno: ");
    string a_materno_txt = leerTexto("A. Materno: ");
    int edad_ent        = leerEntero("Edad: ", 1, 120);
    double nota_dec     = leerNumero("Nota (0 a 20): ", 0, 20);

    // substr recorta textos largos para no desalinear las columnas
    stringstream fila_arch;
    fila_arch << left << setw(20) << nombres_txt.substr(0, 19)
         << setw(15) << a_paterno_txt.substr(0, 14)
         << setw(15) << a_materno_txt.substr(0, 14)
         << setw(8)  << edad_ent
         << setw(8)  << nota_dec;
    return fila_arch.str();
}

void ingresarRegistros(ofstream &archivo_arch) {
    int cantidad_ent = leerEntero("Cuantos registros deseas guardar?: ", 1, 100);

    for (int i = 1; i <= cantidad_ent; i++) {
        cout << "\n--- Registro " << i << " ---" << endl;
        archivo_arch << pedirRegistro() << endl;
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

// Carga solo los registros (salta las 2 lineas de cabecera)
vector<string> cargarRegistros() {
    vector<string> registros_arr;
    ifstream archivo_arch(archivo_cte);
    string linea_txt;
    int numero_ent = 0;
    while (getline(archivo_arch, linea_txt))
        if (++numero_ent > 2 && !linea_txt.empty())
            registros_arr.push_back(linea_txt);
    return registros_arr;
}

// Reescribe el archivo usando uno temporal, para no perder datos si falla
bool guardarRegistros(const vector<string> &registros_arr) {
    const string temporal_cte = "notas.tmp";
    ofstream archivo_arch(temporal_cte);
    if (!archivo_arch)
        return false;
    escribirCabecera(archivo_arch);
    for (size_t i = 0; i < registros_arr.size(); i++)
        archivo_arch << registros_arr[i] << endl;
    archivo_arch.close();
    if (!archivo_arch)
        return false;
    remove(archivo_cte.c_str());
    return rename(temporal_cte.c_str(), archivo_cte.c_str()) == 0;
}

// Muestra los registros numerados y devuelve la posicion elegida (-1 = cancelar)
int elegirRegistro(const vector<string> &registros_arr) {
    if (registros_arr.empty()) {
        cout << "Todavia no hay registros" << endl;
        return -1;
    }
    cout << endl;
    for (size_t i = 0; i < registros_arr.size(); i++)
        cout << setw(4) << right << i + 1 << ". " << registros_arr[i] << endl;
    return leerEntero("Numero de registro (0 para cancelar): ",
                      0, static_cast<int>(registros_arr.size())) - 1;
}

void borrarRegistro() {
    vector<string> registros_arr = cargarRegistros();
    int pos_ent = elegirRegistro(registros_arr);
    if (pos_ent < 0)
        return;

    cout << registros_arr[pos_ent] << endl;
    string r_txt = leerLinea("Borrar este registro? (s/n): ");
    if (r_txt != "s" && r_txt != "S") {
        cout << "Operacion cancelada" << endl;
        return;
    }
    registros_arr.erase(registros_arr.begin() + pos_ent);
    cout << (guardarRegistros(registros_arr) ? "Registro borrado"
                                         : "No se pudo guardar el archivo") << endl;
}

void modificarRegistro() {
    vector<string> registros_arr = cargarRegistros();
    int pos_ent = elegirRegistro(registros_arr);
    if (pos_ent < 0)
        return;

    cout << "\nIngresa los nuevos datos" << endl;
    registros_arr[pos_ent] = pedirRegistro();
    cout << (guardarRegistros(registros_arr) ? "Registro modificado"
                                         : "No se pudo guardar el archivo") << endl;
}

string aMinusculas(string texto_txt) {
    for (size_t i = 0; i < texto_txt.size(); i++)
        texto_txt[i] = tolower(static_cast<unsigned char>(texto_txt[i]));
    return texto_txt;
}

// Busca por nombre o apellido, sin distinguir mayusculas
void buscarRegistro() {
    vector<string> registros_arr = cargarRegistros();
    if (registros_arr.empty()) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    string buscado_txt = aMinusculas(leerTexto("Nombre o apellido a buscar: "));
    int encontrados_ent = 0;
    for (size_t i = 0; i < registros_arr.size(); i++) {
        // los primeros 50 caracteres son nombres y apellidos
        if (aMinusculas(registros_arr[i].substr(0, 50)).find(buscado_txt) != string::npos) {
            cout << registros_arr[i] << endl;
            encontrados_ent++;
        }
    }
    cout << "Coincidencias: " << encontrados_ent << endl;
}

// Promedio, nota mayor, nota menor y aprobados
void mostrarEstadisticas() {
    vector<string> registros_arr = cargarRegistros();
    double suma_dec = 0, mayor_dec = 0, menor_dec = 20;
    int total_ent = 0, aprobados_ent = 0;

    for (size_t i = 0; i < registros_arr.size(); i++) {
        if (registros_arr[i].size() <= 58)
            continue;
        double nota_dec = atof(registros_arr[i].substr(58).c_str());
        suma_dec += nota_dec;
        if (nota_dec > mayor_dec) mayor_dec = nota_dec;
        if (nota_dec < menor_dec) menor_dec = nota_dec;
        if (nota_dec >= nota_aprobatoria_cte) aprobados_ent++;
        total_ent++;
    }
    if (total_ent == 0) {
        cout << "Todavia no hay registros" << endl;
        return;
    }
    cout << "\nAlumnos:      " << total_ent
         << "\nPromedio:     " << suma_dec / total_ent
         << "\nNota mayor:   " << mayor_dec
         << "\nNota menor:   " << menor_dec
         << "\nAprobados:    " << aprobados_ent
         << "\nDesaprobados: " << total_ent - aprobados_ent << endl;
}

int main() {
    int opcion_ent;

    do {
        cout << "\n===== REGISTRO DE NOTAS =====" << endl;
        cout << "1. Escribir (crear archivo nuevo)" << endl;
        cout << "2. Leer registros" << endl;
        cout << "3. Agregar registros" << endl;
        cout << "4. Borrar registro" << endl;
        cout << "5. Modificar registro" << endl;
        cout << "6. Buscar registro" << endl;
        cout << "7. Estadisticas" << endl;
        cout << "8. Salir" << endl;
        opcion_ent = leerEntero("Elige una opcion: ", 1, 8);

        switch (opcion_ent) {
            case 1: escribirArchivo();  break;
            case 2: leerArchivo();      break;
            case 3: agregarRegistros(); break;
            case 4: borrarRegistro();      break;
            case 5: modificarRegistro();   break;
            case 6: buscarRegistro();      break;
            case 7: mostrarEstadisticas(); break;
            case 8: cout << "Hasta luego" << endl; break;
        }
    } while (opcion_ent != 8);

    return 0;
}