#include <iostream>
using namespace std;

int main() {
    double ventas_arr[4][7], total_vendedor_arr[4]={0,0,0,0}, total_dia_arr[7]={0,0,0,0,0,0,0};
    double total_semana_dec=0;
    int i, j;

    cout.setf(ios::fixed);
    cout.precision(2);

    for(i=0;i<4;i++) {
        for(j=0;j<7;j++) {
            do {
            	cout << "REGISTRO DE VENTAS DE 4 VENDEDORES DURANTE LOS 7 DIAS DE LA SEMANA" << endl;
                cout << "Venta del vendedor " << i + 1 << " en el dia "<< j + 1 << ": S/ ";
                cin>>ventas_arr[i][j];
                if(ventas_arr[i][j]<0)
                    cout<<"Error: El monto no puede ser negativo.\n";
            } while(ventas_arr[i][j]<0);
        }
        cout<<"\n";
    }

    for(i=0;i<4;i++) {
        for(j=0;j<7;j++) {
            total_vendedor_arr[i]+=ventas_arr[i][j];
            total_dia_arr[j]+=ventas_arr[i][j];
            total_semana_dec=total_semana_dec+ventas_arr[i][j];
        }
    }

    cout<<" MATRIZ DE VENTAS (S/) \n";
    cout<<"\tD1\tD2\tD3\tD4\tD5\tD6\tD7\n";
    for(i=0;i<4;i++) {
        cout<<"V"<<i+1<<"\t";
        for(j=0;j<7;j++)
            cout<<ventas_arr[i][j]<<"\t";
        cout<<"\n";
    }

    cout<<"\n TOTAL POR VENDEDOR \n";
    for(i=0;i<4;i++)
        cout<<"Vendedor "<<i+1<<":\tS/ "<<total_vendedor_arr[i]<<"\n";

    cout<<"\n TOTAL POR DIA \n";
    for(j=0;j<7;j++)
        cout<<"Dia "<<j+1<<":\tS/ "<<total_dia_arr[j]<<"\n";

    cout<<"\nTotal acumulado de la semana:\tS/ "<<total_semana_dec<<"\n";

    return 0;
}
