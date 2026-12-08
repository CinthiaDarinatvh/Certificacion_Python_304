"""Intentar eliminar un archivo y avisa si el archivo"""
import os
try:
    #Busca el archivo en la carpeta de trabajos
    #He intenta eliminarlo
    os.remove("borrador.txt")
except FileNotFoundError:
    print("El archivo ya existe")