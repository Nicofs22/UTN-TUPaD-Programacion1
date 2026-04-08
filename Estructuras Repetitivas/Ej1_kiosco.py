nombre_cliente= input("Ingrese su nombre: ")
while not nombre_cliente.isalpha():
    print("Sólo se pueden ingresar letras")
    nombre_cliente = input("Ingrese su nombre: ")

cantidad_productos = input("Ingrese la cantidad de productos a comprar: ")

while (not (cantidad_productos.isdigit()) or int(cantidad_productos) == 0):
    print("Por favor ingrese un numero enter mayor a 0")
    cantidad_productos = input("Ingrese la cantidad de productos a comprar: ")

cantidad_productos = int(cantidad_productos)


total_sin_descuento = 0
total_con_descuento = 0

for i in range(1, cantidad_productos + 1):
    precio = input("Por favor ingrese el precio: ")
    while not precio.isdigit():
        print("Por favor ingrese un numero entero")
        precio = input("Por favor ingrese un precio: ")
    
    precio = int(precio)
    total_sin_descuento = total_sin_descuento + precio

    descuento = input("Tiene descuento? S / N: ").upper()
    while not descuento.isalpha():
        print("Por favor ingrese S o N")
        descuento = input("Tiene descuento?  S / N: ").upper()

    if descuento == "S":
        precio_final = precio * 0.90
    else:
        precio_final = precio

    total_con_descuento = total_con_descuento + precio_final

    print(f"Producto {i} - Precio: {int(precio_final)} - Descuento (S/N): {descuento}")

ahorro = total_sin_descuento - total_con_descuento
promedio = float(total_con_descuento / cantidad_productos)

print(f"Cliente: {nombre_cliente}")
print(f"Total sin descuento: ${total_sin_descuento} ")
print(f"Total con descuento: ${total_con_descuento}")
print(f"Ahorro: ${ahorro}")
print(f"Promedio por producto: {promedio}")