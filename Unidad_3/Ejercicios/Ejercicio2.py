#GUARDAR EL TEXTO "TECLADO" EN LA VARIABLE
producto="Teclado"
#DECLARAMOS LA VARIABLE PRECIO Y LE ASIGNAMOS
precio=83.30
#DECLARAMOS LA VARIALE TOTAL
total=precio*3
#DECLARAMOS LA VARIABLE DESCUENTO
descuento=0.15
des=total*descuento
#MOSTRAMOS EL RESULTADO EN PANTALLA
print(f"{producto}:${total:.2f}")
#MOSTRAMOS EL RESULTADO EN LA PANTALLA CON f-stoingy formato
print("{}:$ {:.2f}".format(producto,total))
print("Descuento:",format(descuento,".0%"))
print("{}:$ {:.2f}".format(producto,des))
