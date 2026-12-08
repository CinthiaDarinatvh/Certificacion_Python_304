def crear_archivo():
    try:
        nombre_archivo = input("Escribe tu nombre: ")
        grupo_archivo = input("Escribe tu grupo: ")
        promedio_archivo = input("Escribe tu promedio: ")

        with open("datos.txt", "x", encoding="utf-8") as archivo:
            archivo.write(f"Nombre: {nombre_archivo}\n")
            archivo.write(f"Grupo: {grupo_archivo}\n")
            archivo.write(f"Promedio: {promedio_archivo}\n")

        print("Archivo creado")

    except FileExistsError:
        print("El archivo ya existe")
def leer_archivo():
    with open("datos.txt", "r", encoding="utf-8") as archivo:
        archivo.seek(0)
        #Recorre las lineas una por una
        for linea in archivo:
            print(linea.rstrip("\n"))
print("1.Crear archivo")
print("2.Leer archivo")
opcion = int(input("Introduce tu opcion (1/2)"))
if opcion==1:
    crear_archivo()
elif opcion==2:
    leer_archivo()
else:
    print("Opcion no valida")