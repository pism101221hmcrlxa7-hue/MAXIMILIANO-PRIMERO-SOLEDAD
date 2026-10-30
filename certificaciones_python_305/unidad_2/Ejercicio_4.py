promedio=[9,10,6,5,7]

promedio_bajo=promedio[0]
for contador in promedio:
    if contador<promedio_bajo:
        promedio_bajo=contador
print(promedio_bajo)

promedio_mayor=promedio[0]
for contador in promedio:
    if contador>promedio_mayor:
        promedio_mayor=contador
print(promedio_mayor)