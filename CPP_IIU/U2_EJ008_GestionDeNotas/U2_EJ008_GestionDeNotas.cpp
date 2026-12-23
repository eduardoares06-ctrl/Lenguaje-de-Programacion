#include <iostream>
using namespace std;

int main() {
    int n_ent, i, aprobados_ent=0, desaprobados_ent=0;
    double notas_arr[30], suma_dec=0, promedio_dec, mayor_dec, menor_dec;

    cout.setf(ios::fixed);
    cout.precision(2);

    do {
    	cout << "GESTIONN DE NOTAS " << endl;
        cout << "\nIngrese la cantidad de estudiantes (1-30): "; cin >> n_ent;
        if(n_ent<1 || n_ent>30)
            cout << "Error: N debe estar entre 1 y 30.\n";
    } while(n_ent<1 || n_ent>30);

    cout<<"\n";

    for(i=0;i<n_ent;i++) {
        do {
            cout<<"Nota del estudiante "<<i+1<<": ";
            cin>>notas_arr[i];
            if(notas_arr[i]<0 || notas_arr[i]>20)
                cout<<"Error: la nota debe estar entre 0 y 20.\n";
        } while(notas_arr[i]<0 || notas_arr[i]>20);
    }

    mayor_dec=notas_arr[0];
    menor_dec=notas_arr[0];

    for(i=0;i<n_ent;i++) {
        suma_dec+=notas_arr[i];

        if(notas_arr[i]>mayor_dec)
            mayor_dec=notas_arr[i];

        if(notas_arr[i]<menor_dec)
            menor_dec=notas_arr[i];

        if(notas_arr[i]>=10.5)
            aprobados_ent++;
        else
            desaprobados_ent++;
    }

    promedio_dec=suma_dec/n_ent;

    cout<<"\n RESULTADOS \n";
    cout<<"Promedio general:\t"<<promedio_dec<<"\n";
    cout<<"Nota mas alta:\t\t"<<mayor_dec<<"\n";
    cout<<"Nota mas baja:\t\t"<<menor_dec<<"\n";
    cout<<"Aprobados:\t\t"<<aprobados_ent<<"\n";
    cout<<"Desaprobados:\t\t"<<desaprobados_ent<<"\n";

    return 0;
}
