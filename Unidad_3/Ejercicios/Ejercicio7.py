import os
from tempfile import TemporaryDirectory

#CREA UNA CARPETA TEMPORAL QUE SE LIMPIA AL SALIR DEL BLOQUE WITH
with TemporaryDirectory() as carpeta:
    #CONSTRUYE LA RUTA DE BORRADOR .TXT DENTRO DE LA CARPETA TEMPORAL
    ruta = os.path.join(carpeta,"borrador.txt")
    #EL MODO X CREA UN ARCHIVO NUEVO Y EVITA SOBREESCRIBIRLO
    with open(ruta,"x",encoding="utf-8") as archivo:
        archivo.write("Prueba de eliminación")
    #exist() COMPRUEBA SI A RUTA SI EXISTE E ISFILE() COMPRUEBA SI EL ARCHIVO EXISTE
    print("Existe",os.path.exists(ruta))
    print("Es el archivo",os.path.isfile(ruta))
    #EL BLOQUE WITH OPEN() YA CERRO EL ARCHIVO AHORA SE PUEDE ELIMINAR
    os.remove(ruta)
    print("Aun existe",os.path.exists(ruta))