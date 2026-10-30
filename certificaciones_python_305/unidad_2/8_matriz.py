#Lista de colores ["azul","rojo"]
matriz=[
    [5,8,6],#Fila 1 x 3 columnas 
    [3,9,4],#Fila 2 x 3 columnas
]
#obteniendo el numero total de filas y columnas 
filas=len(matriz)
columnas=len(matriz[0])
#ciclo externo para los indices de las filas (i)
for i in range(0,2):
    #ciclo interno para los indies de las columnas (j)
    for j in range(columnas):
        print(f"Pocision[{i}][{j}]={matriz[i][j]}")