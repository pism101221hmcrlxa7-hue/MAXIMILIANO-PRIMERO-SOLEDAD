#Creando un diccionario en python 
personas={
    "nombre":"Sofia",
    "edad":28,
    "profesion":"Ingenieria",
    "estudiante":False
}
print(personas)
#
print(personas["profesion"])
#se puede usar el metodo .get()
#Es util porque no da error si 
print(personas.get("edad"))
#
personas["edad"]=29
print(personas.get("edad"))
#
personas["ciudad"]="San pepe ranch"
print(personas)