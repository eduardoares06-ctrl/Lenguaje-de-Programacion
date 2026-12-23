//Problema: "El ranking del primer examen"
#include <iostream>
#include <string>
using namespace std;

const int n_cte=8;
const int nota_aprobatoria_cte=11;

void bubbleSort(int v_arr[], int n_ent, long &comparaciones_obj, long &intercambios_obj, int &pasadas_obj) {
    int i=0;
    bool hubo_cambio_log;

    comparaciones_obj=0;
    intercambios_obj=0;
    pasadas_obj=0;

    do {
        hubo_cambio_log=false;
        pasadas_obj++;

        for(int j=0;j<n_ent-1-i;j++) {
            comparaciones_obj++;

            if(v_arr[j]<v_arr[j+1]) {
                int aux_ent=v_arr[j];
                v_arr[j]=v_arr[j+1];
                v_arr[j+1]=aux_ent;

                intercambios_obj++;
                hubo_cambio_log=true;
            }
        }

        i++;
    } while(hubo_cambio_log && i<n_ent-1);
}

void mostrarNotas(int v_arr[], int n_ent) {
    for(int i=0;i<n_ent;i++)
        cout<<v_arr[i]<<" ";

    cout<<"\n";
}

void mostrarRanking(int v_arr[], int n_ent) {
    cout<<"Puesto\tNota\tEstado\n";
    cout<<"------\t----\t------\n";

    for(int i=0;i<n_ent;i++) {
        cout<<i+1<<"\t"<<v_arr[i]<<"\t";

        if(v_arr[i]>=nota_aprobatoria_cte)
            cout<<"Aprobado";
        else
            cout<<"Desaprobado";

        cout<<"\n";
    }
}

void analizar(string titulo_txt, int original_arr[], int n_ent, long &comparaciones_obj, long &intercambios_obj, int &pasadas_obj) {
    int v_arr[n_cte];
    int aprobados_ent=0;
    double suma_dec=0;

    for(int i=0;i<n_ent;i++)
        v_arr[i]=original_arr[i];

    cout<<titulo_txt<<"\n";

    cout<<"Notas antes de ordenar: ";
    mostrarNotas(v_arr,n_ent);
    cout<<"\n";

    bubbleSort(v_arr,n_ent,comparaciones_obj,intercambios_obj,pasadas_obj);

    cout<<"RANKING (mayor a menor)\n";
    mostrarRanking(v_arr,n_ent);
    cout<<"\n";

    for(int i=0;i<n_ent;i++) {
        suma_dec=suma_dec+v_arr[i];

        if(v_arr[i]>=nota_aprobatoria_cte)
            aprobados_ent++;
    }

    cout<<"Promedio del grupo: "<<suma_dec/n_ent<<"\n";
    cout<<"Aprobaron: "<<aprobados_ent<<" de "<<n_ent<<"\n";
    cout<<"Desaprobaron: "<<n_ent-aprobados_ent<<"\n";
    cout<<"\n";

    cout<<"Comparaciones\tIntercambios\tPasadas\n";
    cout<<comparaciones_obj<<"\t\t"<<intercambios_obj<<"\t\t"<<pasadas_obj<<"\n";
    cout<<"\n";
}

int main() {
    int notas_arr[n_cte]={12,17,9,15,20,11,14,8};
    int mejor_arr[n_cte]={20,17,15,14,12,11,9,8};
    int peor_arr[n_cte]={8,9,11,12,14,15,17,20};

    long comp_arr[3];
    long inter_arr[3];
    int pas_arr[3];

    analizar("ESCENARIO 1: Notas reales del grupo",notas_arr,n_cte,comp_arr[0],inter_arr[0],pas_arr[0]);
    analizar("ESCENARIO 2: Mejor caso (ya ordenadas)",mejor_arr,n_cte,comp_arr[1],inter_arr[1],pas_arr[1]);
    analizar("ESCENARIO 3: Peor caso (al reves)",peor_arr,n_cte,comp_arr[2],inter_arr[2],pas_arr[2]);

    cout<<"TABLA COMPARATIVA\n";
    cout<<"Caso\tComp.\tInterc.\tPasadas\n";
    cout<<"Real\t"<<comp_arr[0]<<"\t"<<inter_arr[0]<<"\t"<<pas_arr[0]<<"\n";
    cout<<"Mejor\t"<<comp_arr[1]<<"\t"<<inter_arr[1]<<"\t"<<pas_arr[1]<<"\n";
    cout<<"Peor\t"<<comp_arr[2]<<"\t"<<inter_arr[2]<<"\t"<<pas_arr[2]<<"\n";

    return 0;
}