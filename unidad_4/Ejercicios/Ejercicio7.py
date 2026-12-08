def costo_boletos(cantidad):
    if cantidad <= 0:
        raise ValueError("La cantidad debe ser positiva")
    return cantidad*60
try:
        print(Costo_boletos(0))
except ValueError es error:
    print(error)