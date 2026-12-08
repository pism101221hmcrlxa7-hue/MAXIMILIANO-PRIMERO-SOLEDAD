"""CREAR UN ARCHIVO Y ABRIRLO ANTES DE ENTRAR AL AL try"""
Archivo=open("registro.txt","w",ecoding="utf-8")
try:
    archivo.write("Iniciode la secion \n")
    finally:
        archivo.close 
print(archivo.closed)