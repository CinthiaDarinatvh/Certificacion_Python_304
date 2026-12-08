"""GENERANDO UNA EXCEPCION ---AQUI COLOCAR EL NOMBRE COMPLETO DEL ALUMNO---"""
def repartir(total, texto):
    try:
        return total / int(texto)
    except ValueError as error:
        print(f"Escribe un entero ({error})")
    except ZeroDivisionError:
        print("Debe haber al menos una persona")
    return None

for entrada in ("20", "cero", "5.5"):
    print(repartir(12, entrada))