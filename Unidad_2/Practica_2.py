#CINTHIA DARINA LAZARO NAVARRO
def promedio():
    cal1 = float(input("Ingresa la primera calificacion: "))
    cal2 = float(input("Ingresa la segunda calificacion: "))
    cal3 = float(input("Ingresa la tercera calificacion: "))
    prom = (cal1 + cal2 + cal3) / 3
    if prom> 10:
        raise ValueError("El promedio no debe de ser mayor a diez")
    else:
        return prom
print("El promedio es:", promedio())