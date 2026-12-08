archivo = open("registro.txt", "w", encoding="utf-8")
try:
    archivo.write("Inicio de la sesion \n")
    print(archivo.closed)
finally:
    archivo.close()