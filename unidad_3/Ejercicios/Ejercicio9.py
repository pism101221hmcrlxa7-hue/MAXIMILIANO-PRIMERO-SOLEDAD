import sys
import math
numero=10
numero=int(input)
if len (sys.argv) != 2:
    sys.exit("Uso: python raiz.py NUMERO:")
numeros= float(sys.argv[1])
resultado=math.sqrt(numeros)
print(f"La raiz cuadrada de {numeros} es {resultado}")
