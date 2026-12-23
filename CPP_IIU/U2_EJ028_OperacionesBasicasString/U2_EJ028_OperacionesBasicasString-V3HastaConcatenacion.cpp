#include <iostream>
using namespace std;
int main()
{
cout<< "hello word" <<endl;
string correo_txt="katerinebaldarrago@unap.edu.pe";
cout<<"longitud: "<<correo_txt.length()<<endl;
cout<<"primer caracter "<<correo_txt[0]<<endl;
cout<<"ultimo caracter "<<correo_txt[correo_txt.length()-1]<<endl;
size_t pos_ent=correo_txt.find('@');
if(pos_ent!=string::npos) {
	string usuario_txt=correo_txt.substr(0,pos_ent);
	string dominio_txt=correo_txt.substr(pos_ent+1);
	cout<<"usuario: "<<usuario_txt<<endl;
	cout<<"dominio: "<<dominio_txt<<endl;
}
string saludo_txt="hello";
saludo_txt= saludo_txt+','+"mundo";
saludo_txt +="!";
cout<<saludo_txt<<endl;
	return 0;
}