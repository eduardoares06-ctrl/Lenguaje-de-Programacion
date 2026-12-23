#include <iostream>
#include <iomanip>
#include <string>
using namespace std;

const int n_cte = 7;
string dias_arr[n_cte] = {"Lunes", "Martes", "Miercoles", "Jueves", "Viernes", "Sabado", "Domingo"};

void mostrar(string titulo_txt, int a_arr[]){
	cout << titulo_txt;
	for(int i = 0; i < n_cte; i++){
		cout << a_arr[i] << " ";
	}
	cout << endl;
}

void copiar(int origen_arr[], int destino_arr[]){
	for(int i = 0; i < n_cte; i++){
		destino_arr[i] = origen_arr[i];
	}
}

// Seleccion: mayor a menor
void seleccion(int a_arr[], int &comp_obj, int &interc_obj){
	comp_obj = 0;
	interc_obj = 0;
	for(int i = 0; i < n_cte - 1; i++){
		int pos_ent = i;
		for(int j = i + 1; j < n_cte; j++){
			comp_obj++;
			if(a_arr[j] > a_arr[pos_ent]){
				pos_ent = j;
			}
		}
		if(pos_ent != i){
			int aux_ent = a_arr[i];
			a_arr[i] = a_arr[pos_ent];
			a_arr[pos_ent] = aux_ent;
			interc_obj++;
		}
	}
}

// Insercion: mayor a menor (desplazamientos = movimientos)
void insercion(int a_arr[], int &comp_obj, int &mov_obj){
	comp_obj = 0;
	mov_obj = 0;
	for(int i = 1; i < n_cte; i++){
		int clave_ent = a_arr[i];
		int j = i - 1;
		while(j >= 0){
			comp_obj++;
			if(a_arr[j] < clave_ent){
				a_arr[j + 1] = a_arr[j];
				mov_obj++;
				j--;
			}
			else{
				break;
			}
		}
		a_arr[j + 1] = clave_ent;
	}
}

// Busqueda secuencial del gasto maximo en la lista original
int buscarMayor(int a_arr[], int &comp_obj){
	comp_obj = 0;
	int maximo_ent = a_arr[0];
	int pos_ent = 0;
	for(int i = 1; i < n_cte; i++){
		comp_obj++;
		if(a_arr[i] > maximo_ent){
			maximo_ent = a_arr[i];
			pos_ent = i;
		}
	}
	return pos_ent;
}

void probar(string nombre_txt, int base_arr[]){
	int a_arr[n_cte], b_arr[n_cte];
	int cs_ent, is_ent, ci_ent, mi_ent;
	copiar(base_arr, a_arr);
	copiar(base_arr, b_arr);
	seleccion(a_arr, cs_ent, is_ent);
	insercion(b_arr, ci_ent, mi_ent);
	cout << "\n--- " << nombre_txt << " ---" << endl;
	mostrar("Entrada:    ", base_arr);
	mostrar("Seleccion:  ", a_arr);
	cout << "  Comparaciones: " << cs_ent << " | Intercambios: " << is_ent << endl;
	mostrar("Insercion:  ", b_arr);
	cout << "  Comparaciones: " << ci_ent << " | Desplazamientos: " << mi_ent << endl;
}

int main(){
	int gastos_arr[n_cte] = {12, 5, 20, 8, 15, 3, 10};
	int orden_arr[n_cte];

	// 1. Ordenar con seleccion
	copiar(gastos_arr, orden_arr);
	int comp_s_ent, int_s_ent;
	seleccion(orden_arr, comp_s_ent, int_s_ent);
	cout << "=== 1. ORDENAMIENTO POR SELECCION (mayor a menor) ===" << endl;
	mostrar("Original: ", gastos_arr);
	mostrar("Ordenado: ", orden_arr);

	// 2. Total, promedio, dias sobre el promedio
	int total_ent = 0;
	for(int i = 0; i < n_cte; i++){
		total_ent += gastos_arr[i];
	}
	double promedio_dec = (double)total_ent / n_cte;
	int sobre_ent = 0;
	for(int i = 0; i < n_cte; i++){
		if(gastos_arr[i] > promedio_dec){
			sobre_ent++;
		}
	}
	cout << "\n=== 2. ESTADISTICAS ===" << endl;
	cout << "Total: S/ " << total_ent << endl;
	cout << fixed << setprecision(2);
	cout << "Promedio: S/ " << promedio_dec << endl;
	cout << "Dias por encima del promedio: " << sobre_ent << endl;

	// 3. Busqueda secuencial
	int comp_b_ent;
	int pos_ent = buscarMayor(gastos_arr, comp_b_ent);
	cout << "\n=== 3. BUSQUEDA SECUENCIAL ===" << endl;
	cout << "Gasto mas alto: S/ " << gastos_arr[pos_ent] << " el dia " << dias_arr[pos_ent] << " (" << comp_b_ent << " comparaciones)" << endl;

	// 4. Seleccion vs insercion
	int b_arr[n_cte], comp_i_ent, mov_i_ent;
	copiar(gastos_arr, b_arr);
	insercion(b_arr, comp_i_ent, mov_i_ent);
	cout << "\n=== 4. SELECCION vs INSERCION (lista original) ===" << endl;
	cout << "Seleccion -> Comparaciones: " << comp_s_ent << " | Intercambios: " << int_s_ent << endl;
	cout << "Insercion -> Comparaciones: " << comp_i_ent << " | Desplazamientos: " << mov_i_ent << endl;

	// 5. Escenarios extra
	int ya_ordenado_arr[n_cte] = {20, 15, 12, 10, 8, 5, 3};
	int invertido_arr[n_cte] = {3, 5, 8, 10, 12, 15, 20};
	cout << "\n=== 5. ESCENARIOS EXTRA ===";
	probar("Ya ordenado (mayor a menor)", ya_ordenado_arr);
	probar("Invertido (menor a mayor)", invertido_arr);

	return 0;
}