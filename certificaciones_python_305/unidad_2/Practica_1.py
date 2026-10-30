alumnos=["Vaneza","Emanuel","Monze","Julio","Paola","Rosalia","francisco","Adriana","Max","Carlos"]
color=input("Ingresa el nombre del alumno: ")
promedio=[9,10,6,5,7]

promedio_bajo=promedio[0]
for contador in promedio:
    if contador<promedio_bajo:
        promedio_bajo=contador
print(promedio_bajo)
