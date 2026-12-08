def suma(a,b):
    return a+b 
def resta(a,b):
    return a-b 
def multiplicacion(a,b):
    return a*b 
def division(a,b):
    return a/b 
try:
    num1=float(input("Ingresa tu primer numero: "))
    num2=float(input("Ingresa tu segumdo numero: "))
except ValueError:
    print("solo escribe un numero")
except ZeroDivisionError:
    print("escribe numeros mas grandes que 0")
else:
    print("suma :", suma(num1,num2))
    print("resta :", resta(num1,num2))
    print("multiplicacion :", multiplicacion(num1,num2))
    print("division :", division(num1,num2))
finally:
    print("operacion exitosa")     

    