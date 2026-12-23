#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int n_cte = 8;

struct Plato{
	string nombre_txt;
	double precio_dec;
	int unidades_ent;
	double ingreso_dec;
};

// Datos del enunciado (en el orden de la pizarra)
Plato datos_arr[n_cte] = {
	{"Aji de gallina", 8, 45, 0},
	{"Chairo", 5, 60, 0},
	{"Trucha frita", 12, 25, 0},
	{"Lomo saltado", 10, 50, 0},
	{"Sopa de quinua", 4, 70, 0},
	{"Pollo broaster", 9, 40, 0},
	{"Cuy chactado", 25, 8, 0},
	{"Tallarin saltado", 7, 30, 0}
};

const double limite_cte = 250;

void copiar(Plato origen_arr[], Plato destino_arr[]){
	for(int i = 0; i < n_cte; i++){
		destino_arr[i] = origen_arr[i];
	}
}

void mostrar(string titulo_txt, Plato a_arr[]){
	cout << titulo_txt << endl;
	for(int i = 0; i < n_cte; i++){
		cout << "  " << (i + 1) << ". " << left << setw(18) << a_arr[i].nombre_txt << right
			<< "S/ " << setw(6) << a_arr[i].ingreso_dec << "  (" << a_arr[i].unidades_ent << " und)" << endl;
	}
}

// Criterios: 1) mayor ingreso, 2) si empatan, mayor cantidad de unidades
bool debeIntercambiar(Plato x_obj, Plato y_obj){
	if(x_obj.ingreso_dec < y_obj.ingreso_dec){
		return true;
	}
	if(x_obj.ingreso_dec == y_obj.ingreso_dec && x_obj.unidades_ent < y_obj.unidades_ent){
		return true;
	}
	return false;
}

// Burbuja con bandera
void burbuja(Plato a_arr[], int &comp_obj, int &interc_obj, int &pasadas_obj){
	comp_obj = 0;
	interc_obj = 0;
	pasadas_obj = 0;
	bool hubo_cambio_log = true;
	for(int i = 0; i < n_cte - 1 && hubo_cambio_log; i++){
		hubo_cambio_log = false;
		pasadas_obj++;
		for(int j = 0; j < n_cte - 1 - i; j++){
			comp_obj++;
			if(debeIntercambiar(a_arr[j], a_arr[j + 1])){
				Plato aux_obj = a_arr[j];
				a_arr[j] = a_arr[j + 1];
				a_arr[j + 1] = aux_obj;
				interc_obj++;
				hubo_cambio_log = true;
			}
		}
	}
}

// Busqueda secuencial por nombre: devuelve puesto (1..N) o -1
int buscarPorNombre(Plato a_arr[], string nombre_txt, int &comp_obj){
	comp_obj = 0;
	for(int i = 0; i < n_cte; i++){
		comp_obj++;
		if(a_arr[i].nombre_txt == nombre_txt){
			return i + 1;
		}
	}
	return -1;
}

// Primer plato del ranking con ingreso menor al limite
int buscarMenorLimite(Plato a_arr[], int &comp_obj){
	comp_obj = 0;
	for(int i = 0; i < n_cte; i++){
		comp_obj++;
		if(a_arr[i].ingreso_dec < limite_cte){
			return i + 1;
		}
	}
	return -1;
}

void probar(string nombre_txt, Plato base_arr[]){
	Plato a_arr[n_cte];
	int c_ent, s_ent, p_ent;
	copiar(base_arr, a_arr);
	burbuja(a_arr, c_ent, s_ent, p_ent);
	cout << "\n--- " << nombre_txt << " ---" << endl;
	cout << "Comparaciones: " << c_ent << " | Intercambios: " << s_ent << " | Pasadas: " << p_ent << endl;
}

int main(){
	// 1. Ingreso de cada plato
	for(int i = 0; i < n_cte; i++){
		datos_arr[i].ingreso_dec = datos_arr[i].precio_dec * datos_arr[i].unidades_ent;
	}
	cout << fixed << setprecision(2);
	cout << "=== 1. INGRESO DE CADA PLATO ===" << endl;
	for(int i = 0; i < n_cte; i++){
		cout << left << setw(18) << datos_arr[i].nombre_txt << right << "S/ " << datos_arr[i].precio_dec
			<< " x " << datos_arr[i].unidades_ent << " = S/ " << datos_arr[i].ingreso_dec << endl;
	}

	// 2. Ranking con burbuja con bandera
	Plato ranking_arr[n_cte];
	int comp_ent, interc_ent, pasadas_ent;
	copiar(datos_arr, ranking_arr);
	burbuja(ranking_arr, comp_ent, interc_ent, pasadas_ent);
	cout << "\n=== 2. RANKING (burbuja con bandera) ===" << endl;
	mostrar("Ranking:", ranking_arr);

	// 3. Totales, promedio, platos sobre el promedio, plato mas vendido
	double total_dec = 0;
	int unidades_totales_ent = 0;
	for(int i = 0; i < n_cte; i++){
		total_dec += datos_arr[i].ingreso_dec;
		unidades_totales_ent += datos_arr[i].unidades_ent;
	}
	double promedio_dec = total_dec / n_cte;
	int sobre_ent = 0;
	int mas_vendido_ent = 0;
	for(int i = 0; i < n_cte; i++){
		if(datos_arr[i].ingreso_dec > promedio_dec){
			sobre_ent++;
		}
		if(datos_arr[i].unidades_ent > datos_arr[mas_vendido_ent].unidades_ent){
			mas_vendido_ent = i;
		}
	}
	cout << "\n=== 3. ESTADISTICAS ===" << endl;
	cout << "Ingreso total: S/ " << total_dec << endl;
	cout << "Ingreso promedio: S/ " << promedio_dec << endl;
	cout << "Platos que superan el promedio: " << sobre_ent << endl;
	cout << "Unidades totales: " << unidades_totales_ent << endl;
	cout << "Plato mas vendido: " << datos_arr[mas_vendido_ent].nombre_txt << " (" << datos_arr[mas_vendido_ent].unidades_ent << " und)" << endl;

	// 4. Busquedas secuenciales sobre el ranking
	int cb_ent;
	cout << "\n=== 4. BUSQUEDA SECUENCIAL ===" << endl;
	string buscado1_txt = "Lomo saltado";
	string buscado2_txt = "Pizza";
	int pos_ent = buscarPorNombre(ranking_arr, buscado1_txt, cb_ent);
	cout << "(a) '" << buscado1_txt << "': ";
	if(pos_ent != -1){
		cout << "puesto " << pos_ent << " (" << cb_ent << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << cb_ent << " comparaciones)" << endl;
	}
	pos_ent = buscarPorNombre(ranking_arr, buscado2_txt, cb_ent);
	cout << "(a) '" << buscado2_txt << "': ";
	if(pos_ent != -1){
		cout << "puesto " << pos_ent << " (" << cb_ent << " comparaciones)" << endl;
	}
	else{
		cout << "no existe (" << cb_ent << " comparaciones)" << endl;
	}
	pos_ent = buscarMenorLimite(ranking_arr, cb_ent);
	cout << "(b) Primer plato con ingreso < S/ " << limite_cte << ": ";
	if(pos_ent != -1){
		cout << ranking_arr[pos_ent - 1].nombre_txt << " en el puesto " << pos_ent << " (" << cb_ent << " comparaciones)" << endl;
	}
	else{
		cout << "ninguno (" << cb_ent << " comparaciones)" << endl;
	}

	// 5. Conteos y escenarios extra
	cout << "\n=== 5. COMPARACIONES, INTERCAMBIOS Y PASADAS ===" << endl;
	cout << "Lista original -> Comparaciones: " << comp_ent << " | Intercambios: " << interc_ent << " | Pasadas: " << pasadas_ent << endl;

	Plato ya_ordenado_arr[n_cte];
	Plato invertido_arr[n_cte];
	copiar(ranking_arr, ya_ordenado_arr);
	for(int i = 0; i < n_cte; i++){
		invertido_arr[i] = ranking_arr[n_cte - 1 - i];
	}
	probar("Escenario: ya ordenado", ya_ordenado_arr);
	probar("Escenario: invertido", invertido_arr);

	return 0;
}