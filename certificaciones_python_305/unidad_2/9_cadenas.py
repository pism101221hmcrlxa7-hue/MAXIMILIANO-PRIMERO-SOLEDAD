#Cadenas y concatenacion con (+)
cadena1='Hola'
cadena2='Mundo'
multilinea="""Esto es una caden
de varias lineas"""
print(cadena1 + cadena2 + multilinea)
#Cadenas y repeticion 
eco="ja"*3
print(eco)
#Cambia una cadena de minusculas a mayusculas
tu_nombre='Max'
print(tu_nombre.upper())
#cambiar una cadena de mayuscula a minuscula
print(tu_nombre.lower())
#remplazar texto en una cadena 
frase="Me gusta programacion"
print(frase.replace("programacion","matematicas"))
#Formato de concatenar cadenas con valores (F-String)
edad=17
Nombre='Max'
mensaje=f"Hola, me llamo {Nombre} y tengo\n{edad}años"
print(mensaje)
#Contar los caracteres de una cadena 
texto= "!Felicidades por aun continuar en el CECY!!!"
cantidad_caracteres=len(texto)
print(cantidad_caracteres)
#comprobar si un texto contiene una palabra 
oracion="Aprender python es divertido"
if "java" in oracion:
    print("Encontrado")
else:
 print("No esta")
#Validar contenido de una cadena 
ncadena="12"
print(ncadena.isalpha())#True 
print(ncadena.isdigit())#False  