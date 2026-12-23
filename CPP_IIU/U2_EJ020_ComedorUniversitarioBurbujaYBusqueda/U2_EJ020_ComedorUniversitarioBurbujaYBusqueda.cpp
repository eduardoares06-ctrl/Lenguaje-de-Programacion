#include <iostream>
#include <iomanip>
using namespace std;

// ORDENAMIENTO BURBUJA CON BANDERA
void burbuja(string p_arr[], int precio_arr[], int u_arr[],
             int ing_arr[], int n_ent, int &comp_obj,
             int &inter_obj, int &pasadas_obj) {

    comp_obj=0;
    inter_obj=0;
    pasadas_obj=0;
    bool bandera_log=true;

    while(bandera_log && pasadas_obj<n_ent-1) {
        bandera_log=false;
        pasadas_obj++;

        for(int j=0; j<n_ent-pasadas_obj; j++) {
            comp_obj++;

            if(ing_arr[j]<ing_arr[j+1] ||
              (ing_arr[j]==ing_arr[j+1] && u_arr[j]<u_arr[j+1])) {

                int aux_ent=ing_arr[j];
                ing_arr[j]=ing_arr[j+1];
                ing_arr[j+1]=aux_ent;

                aux_ent=precio_arr[j];
                precio_arr[j]=precio_arr[j+1];
                precio_arr[j+1]=aux_ent;

                aux_ent=u_arr[j];
                u_arr[j]=u_arr[j+1];
                u_arr[j+1]=aux_ent;

                string temp_txt=p_arr[j];
                p_arr[j]=p_arr[j+1];
                p_arr[j+1]=temp_txt;

                inter_obj++;
                bandera_log=true;
            }
        }
    }
}

// MOSTRAR TABLA
void mostrar(string p_arr[], int precio_arr[], int u_arr[],
             int ing_arr[], int n_ent) {

    cout << "\n";
    cout << left << setw(22) << "PLATO"
         << setw(12) << "PRECIO"
         << setw(12) << "UNIDADES"
         << "INGRESO\n";

    cout << "--------------------------------------------------\n";

    for(int i=0; i<n_ent; i++) {
        cout << left << setw(22) << p_arr[i]
             << setw(12) << precio_arr[i]
             << setw(12) << u_arr[i]
             << ing_arr[i] << endl;
    }
}

// PROCESAR ESCENARIOS
void escenario(string nombre_txt, string p_arr[],
               int precio_arr[], int u_arr[], int ing_arr[], int n_ent) {

    int c_ent, in_ent, pa_ent;

    cout << "\n========================================";
    cout << "\n" << nombre_txt;
    cout << "\n========================================";

    burbuja(p_arr,precio_arr,u_arr,ing_arr,n_ent,c_ent,in_ent,pa_ent);

    mostrar(p_arr,precio_arr,u_arr,ing_arr,n_ent);

    cout << "\nComparaciones: " << c_ent;
    cout << "\nIntercambios: " << in_ent;
    cout << "\nPasadas: " << pa_ent << endl;
}

int main() {
    const int n_cte=8;

    string platos_arr[8]={
        "Aji de gallina","Chairo","Trucha frita",
        "Lomo saltado","Sopa de quinua",
        "Pollo broaster","Cuy chactado",
        "Tallarin saltado"
    };

    int precio_arr[8]={8,5,12,10,4,9,25,7};
    int unidades_arr[8]={45,60,25,50,70,40,8,30};
    int ingreso_arr[8];

    int total_ent=0, total_u_ent=0, mayores_ent=0;
    int mayor_ent=0, pos_ent=0;

    cout << "\n========================================";
    cout << "\n       MENU DEL COMEDOR UNIVERSITARIO";
    cout << "\n========================================";

    // CALCULAR INGRESOS
    for(int i=0; i<n_cte; i++) {
        ingreso_arr[i]=precio_arr[i]*unidades_arr[i];
        total_ent+=ingreso_arr[i];
        total_u_ent+=unidades_arr[i];

        if(unidades_arr[i]>unidades_arr[mayor_ent])
            mayor_ent=i;
    }

    cout << "\n\nVENTAS DE LA SEMANA";
    mostrar(platos_arr,precio_arr,unidades_arr,ingreso_arr,n_cte);

    // ESTADISTICAS
    float promedio_dec=(float)total_ent/n_cte;

    for(int i=0; i<n_cte; i++)
        if(ingreso_arr[i]>promedio_dec)
            mayores_ent++;

    cout << "\n========================================";
    cout << "\n             ESTADISTICAS";
    cout << "\n========================================";

    cout << "\nIngreso total: S/ " << total_ent;
    cout << "\nPromedio: S/ " << fixed << setprecision(2) << promedio_dec;
    cout << "\nPlatos sobre el promedio: " << mayores_ent;
    cout << "\nUnidades totales: " << total_u_ent;
    cout << "\nPlato mas vendido: " << platos_arr[mayor_ent];
    cout << "\nUnidades vendidas: " << unidades_arr[mayor_ent];

    // BUSQUEDA SECUENCIAL
    cout << "\n\n========================================";
    cout << "\n          BUSQUEDA SECUENCIAL";
    cout << "\n========================================";

    string buscar_txt="Trucha frita";
    int encontrado_ent=-1;

    for(int i=0; i<n_cte; i++) {
        if(platos_arr[i]==buscar_txt) {
            encontrado_ent=i;
            break;
        }
    }

    cout << "\nBuscar: " << buscar_txt;

    if(encontrado_ent!=-1)
        cout << "\nEncontrado en orden original: " << encontrado_ent+1;
    else
        cout << "\nNo encontrado";

    buscar_txt="Arroz chaufa";
    encontrado_ent=-1;

    for(int i=0; i<n_cte; i++)
        if(platos_arr[i]==buscar_txt) {
            encontrado_ent=i;
            break;
        }

    cout << "\nBuscar: " << buscar_txt;

    if(encontrado_ent==-1)
        cout << "\nNo encontrado";

    // COPIAS PARA ORDENAR
    string p_arr[8];
    int pr_arr[8], u_arr[8], ing_arr[8];

    for(int i=0; i<n_cte; i++) {
        p_arr[i]=platos_arr[i];
        pr_arr[i]=precio_arr[i];
        u_arr[i]=unidades_arr[i];
        ing_arr[i]=precio_arr[i]*unidades_arr[i];
    }

    int c_ent,in_ent,pa_ent;

    burbuja(p_arr,pr_arr,u_arr,ing_arr,n_cte,c_ent,in_ent,pa_ent);

    cout << "\n\n========================================";
    cout << "\n          RANKING DE INGRESOS";
    cout << "\n========================================";

    mostrar(p_arr,pr_arr,u_arr,ing_arr,n_cte);

    cout << "\nComparaciones: " << c_ent;
    cout << "\nIntercambios: " << in_ent;
    cout << "\nPasadas: " << pa_ent;

    // PRIMER INGRESO MENOR A 250
    cout << "\n\nPRIMER PLATO CON INGRESO MENOR A S/ 250";

    for(int i=0; i<n_cte; i++) {
        if(ing_arr[i]<250) {
            cout << "\nPlato: " << p_arr[i];
            cout << "\nPuesto: " << i+1;
            cout << "\nIngreso: S/ " << ing_arr[i];
            break;
        }
    }

    // MEJOR CASO
    string pm_arr[8];
    int prm_arr[8], um_arr[8], im_arr[8];

    for(int i=0; i<n_cte; i++) {
        pm_arr[i]=p_arr[i];
        prm_arr[i]=pr_arr[i];
        um_arr[i]=u_arr[i];
        im_arr[i]=ing_arr[i];
    }

    escenario("MEJOR CASO: YA ORDENADO",
              pm_arr,prm_arr,um_arr,im_arr,n_cte);

    // PEOR CASO: INVERTIDO
    string pi_arr[8];
    int pri_arr[8], ui_arr[8], ii_arr[8];

    for(int i=0; i<n_cte; i++) {
        int j=n_cte-1-i;
        pi_arr[i]=p_arr[j];
        pri_arr[i]=pr_arr[j];
        ui_arr[i]=u_arr[j];
        ii_arr[i]=ing_arr[j];
    }

    escenario("PEOR CASO: INVERTIDO",
              pi_arr,pri_arr,ui_arr,ii_arr,n_cte);

    cout << "\n========================================";
    cout << "\n             FIN DEL PROGRAMA";
    cout << "\n========================================\n";

    return 0;
}