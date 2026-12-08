"""GENERANDO UNA EXCEPCION ---AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO---"""
for texto in ("12", "doce"):
    print(f"Entrada: {texto}")
    try:
        numero = int(texto)
        print(f"Convertido: {numero}")
    except ValueError:
        print("No se pudo convertir")
    print("Fin del intento")