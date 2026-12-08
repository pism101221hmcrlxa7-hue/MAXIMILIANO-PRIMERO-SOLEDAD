#Ejemplo con x crear un archivo nuevo,si el archivo
#Archivo ya existe se genera un error 
try:
    with open("asistentes.txt","x", encoding="utf-8") as archivo:
        archivo.write("Marta\n")
        print("Archivo creado")
except FileExistsError:
    print("El archivo ya exixte")