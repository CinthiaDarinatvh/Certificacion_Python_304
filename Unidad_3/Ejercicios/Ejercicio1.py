# SOLICITAMOS EL DATO CLIENTE
clientes = input("Nombre: ").strip()
# SOLICITAMOS EL DATO CANTIDAD
cantidad = int(input("Cantidad: "))
# SOLICITAMOS EL DATO PRECIO
precio = float(input("Precio por una unidad: "))
subtotal = precio * cantidad
# MOSTRAMOS EL SUBTOTAL
print(f"{clientes}|{subtotal}|{subtotal:.2f}")