#Definir Texto base con {}
plantilla"{}|Subtotal|{:.2f}"
clientes="Max"
subtotal=300.60
expresion=plantilla.format(cliente,subtotal)
print(expresion) 