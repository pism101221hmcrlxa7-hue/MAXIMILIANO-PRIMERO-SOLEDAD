#Definir Texto base con {}
plantilla="{}|Edad|{:.2f}|Peso|{:.3f}"
clientes="Max"
Edad=15
Peso=70
expresion=plantilla.format(clientes,Edad,Peso)
print(expresion) 
