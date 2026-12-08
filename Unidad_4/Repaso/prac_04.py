"""GENERANDO UNA EXCEPCION ---AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO---"""
def convertir_a_metros(texto):
    try:
        centimetros = float(texto)
    except ValueError:
        print("Dato invalido")
    else:
        metros = centimetros / 100
        print(f"{metros} m")

convertir_a_metros("250")
convertir_a_metros("dos")