from contador import contar_archivos_por_extension


def mostrar_resultados(conteo):
    total = sum(conteo.values())

    print("\nResumen de archivos por extension")
    print("-" * 35)

    if total == 0:
        print("No se encontraron archivos en la carpeta indicada.")
        return

    for extension, cantidad in sorted(conteo.items()):
        print(f"{extension}: {cantidad}")

    print("-" * 35)
    print(f"Total de archivos: {total}")


def main():
    print("Contador de archivos por extension")
    ruta = input("Ingresa la ruta de la carpeta: ").strip()

    if ruta == "":
        print("Error: debes ingresar una ruta.")
        return

    try:
        conteo = contar_archivos_por_extension(ruta)
        mostrar_resultados(conteo)
    except FileNotFoundError as error:
        print(f"Error: {error}")
    except NotADirectoryError as error:
        print(f"Error: {error}")
    except PermissionError:
        print("Error: no tienes permisos para leer esa carpeta.")
    except OSError as error:
        print(f"Error inesperado al leer la carpeta: {error}")


if __name__ == "__main__":
    main()
