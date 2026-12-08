"""Eliminar un borrador y avisar si el archivo no existe"""
import os #Permite eliminar un archivo con os.remove()
try:
    #Buscar el archivo en la carpeta de trabajo e intentar eliminarlo
    os.remove("grupo_nuevo.txt")
except FileExistsError:
        #Si en python no encuentra el arhivo, muestra este mensaje
        print("El archivo ya no existe")