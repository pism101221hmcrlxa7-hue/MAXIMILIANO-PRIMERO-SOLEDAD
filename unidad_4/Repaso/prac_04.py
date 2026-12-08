def mostrar_temperatura(texto):
    try:
        grados = float(texto)
    except ValueError:
        print("Temperatua invalida")
    else:
        print(f"Temperatura: {grados:.1f} °c")

mostrar_temperatura("22.5")
mostrar_temperatura("frio")