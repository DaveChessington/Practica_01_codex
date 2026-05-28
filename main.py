"""Entry point: intenta abrir la interfaz Qt y retorna a modo consola si no está disponible."""

import sys


def run_console_mode():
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

    print("Contador de archivos por extension (modo consola)")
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


def main():
    try:
        from PyQt5.QtWidgets import QApplication
        from gui import MainWindow

        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())
    except Exception:
        run_console_mode()


if __name__ == "__main__":
    main()
