colores=["Azul","Morado","Rojo","Amarillo","Verde"]
color=input("Ingresa el color: ")#Naranja
encontrado=False
for contador in colores:
    print(colores)
    #si el color actual es "Rojo," detener el bucle
    if contador == color:
        print("Color encontrado! Saliendo del bucle")
        encontrado = True
        break
if not encontrado:
    print("El color,",color,"no es encontrado")