#include <iostream>
using namespace std;

int main() {
    int n_ent, i, limite_ent, total_ent=0, bajo_limite_ent=0;
    int stock_arr[20], mayor_ent, menor_ent, pos_mayor_ent=0, pos_menor_ent=0;

    do {
    	cout << "GESTION DEL STOCK DE UN CONJUNTO DE N PRODUCTOS (N ingresado por el usuario, entre 1 y 20)" << endl;
        cout<<"Ingrese la cantidad de productos (1-20): ";
        cin>>n_ent;
        if(n_ent<1 || n_ent>20)
            cout<<"Error: N debe estar entre 1 y 20.\n";
    } while(n_ent<1 || n_ent>20);

    cout<<"\n";

    for(i=0;i<n_ent;i++) {
        do {
            cout<<"Unidades del producto "<<i+1<<": ";
            cin>>stock_arr[i];
            if(stock_arr[i]<0)
                cout<<"Error: las unidades no pueden ser negativas.\n";
        } while(stock_arr[i]<0);
    }

    do {
        cout<<"\nIngrese el limite minimo de stock (L): "; cin >> limite_ent;
        if(limite_ent<0)
            cout<<"Error: el limite no puede ser negativo.\n";
    } while(limite_ent<0);

    mayor_ent=stock_arr[0];
    menor_ent=stock_arr[0];

    for(i=0;i<n_ent;i++) {
        total_ent+=stock_arr[i];

        if(stock_arr[i]>mayor_ent) {
            mayor_ent=stock_arr[i];
            pos_mayor_ent=i;
        }

        if(stock_arr[i]<menor_ent) {
            menor_ent=stock_arr[i];
            pos_menor_ent=i;
        }

        if(stock_arr[i]<limite_ent)
            bajo_limite_ent++;
    }

    cout<<"\n--- REPORTE DE INVENTARIO ---\n";
    cout<<"Total en existencia:\t"<<total_ent<<" unidades\n";
    cout<<"Mayor stock:\t\tProducto "<<pos_mayor_ent+1<<" (indice "<<pos_mayor_ent+1<<") con "<<mayor_ent<<" unidades\n";
    cout<<"Menor stock:\t\tProducto "<<pos_menor_ent+1<<" (indice "<<pos_menor_ent+1<<") con "<<menor_ent<<" unidades\n";
    cout<<"Productos bajo L="<<limite_ent<<":\t"<<bajo_limite_ent<<"\n";

    if(bajo_limite_ent>0)
        cout<<"\nALERTA: hay "<<bajo_limite_ent<<" producto(s) que requieren reabastecimiento.\n";
    else
        cout<<"\nTodos los productos cumplen con el stock minimo.\n";

    return 0;
}
