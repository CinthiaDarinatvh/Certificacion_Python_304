def mostrar_promedio(*calificaciones):
    print(sum(calificaciones) / len(calificaciones))
def calcular_promedio(*calificaciones):
    return sum(calificaciones) / len(calificaciones)
cal1 = float(input("Dame la calificacion 1: "))
cal2 = float(input("Dame la calificacion 2: "))
cal3 = float(input("Dame la calificacion 3: "))
cal4 = float(input("Dame la calificacion 4: "))

print(calcular_promedio(cal1, cal2, cal3, cal4))