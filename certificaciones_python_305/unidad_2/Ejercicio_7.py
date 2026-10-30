#El mapa del tesoro
mapa=[
    [".",".",".","."],
    [".",".","B","."],
    [".",".",".","."],
    [".",".","A","."]

]
filas=len(mapa)
columnas=len(mapa[0])
#Recorriendo la matriz con ciclos anidados 
#ciclo externo para manejar filas [i]
for i in range(filas):
    #ciclo externo para manejar columnas(j)
    for j in range(columnas):
        #verificamos si encontramos el tesoro 
        if mapa[i][j]=="A":
            print(f"Tesoro encontrado en la pocision [{i}][{j}]")
        if mapa[i][j]=="B":
            print(f"Tesoro encontrado en la pocision [{i}][{j}]")