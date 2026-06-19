precios_frutas = {"Uvas": 2500, "Naranjas": 1000, "Manzanas": 1500, "Frutillas": 3000, "Duraznos": 2000}
fruta_buscada = input("Ingrese el nombre de la fruta: ").strip().lower()
if fruta_buscada.capitalize() in precios_frutas:
    try:
        cantidad = float(input(f"Ingrese la cantidad vendida en kg: "))
        precio_unitario = precios_frutas[fruta_buscada.capitalize()]
        precio_total = precio_unitario * cantidad
        print(f"\n---Detalle de la venta---")
        print(f"Fruta: {fruta_buscada.capitalize()}")
        print(f"Cantidad: {cantidad} kg")
        print(f"Precio unitario: ${precio_unitario}")
        print(f"Precio total: ${precio_total}")
    except ValueError:
        print("Error: Por Favor ingrese un numero valido para la cantidad.")
else:
    print(f"Lo sentimos, la fruta buscada no esta en nuestro inventario.")