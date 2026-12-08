#Solicitamos el dato cliente
cliente=input("Nombre:")
#Solisitamos el dato cantidad 
cantidad=int(input("Cantidad:"))
#Solicitamos el dato precio
precio=float(input("Precio:"))
#Calcular rl total
total=precio*cantidad
#Mostramos el total 
print(f"El total de tu compra es:{total} , estimado: {cliente}")