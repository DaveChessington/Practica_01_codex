from pathlib import Path


SIN_EXTENSION = "sin_extension"


def validar_carpeta(ruta):
    """
    Valida que la ruta exista y sea una carpeta.
    Devuelve un objeto Path si la ruta es valida.
    """
    carpeta = Path(ruta)

    if not carpeta.exists():
        raise FileNotFoundError("La ruta indicada no existe.")

    if not carpeta.is_dir():
        raise NotADirectoryError("La ruta indicada no es una carpeta.")

    return carpeta


def obtener_extension(archivo):
    """
    Obtiene la extension de un archivo.
    Si no tiene extension, devuelve la categoria 'sin_extension'.
    """
    extension = archivo.suffix.lower()

    if extension == "":
        return SIN_EXTENSION

    return extension


def contar_archivos_por_extension(ruta):
    """
    Cuenta los archivos de una carpeta agrupandolos por extension.
    No recorre subcarpetas en esta primera version.
    """
    carpeta = validar_carpeta(ruta)
    conteo = {}

    for elemento in carpeta.iterdir():
        if elemento.is_file():
            extension = obtener_extension(elemento)
            conteo[extension] = conteo.get(extension, 0) + 1

    return conteo
