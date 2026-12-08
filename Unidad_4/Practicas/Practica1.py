def convertir(minutos):
    horas = minutos // 60
    resto = minutos - horas * 60
    print(f"Son {horas} horas y {resto} minutos")
texto = input("¿Cuantos minutos? ")
try:
    minutos = int(texto)
    convertir(minutos)
except ValueError:
    print("Escribe un numero entero")