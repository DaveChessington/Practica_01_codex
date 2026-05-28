# Contador de archivos por extension

Utileria sencilla en Python para contar archivos agrupados por extension dentro de una carpeta.

## Requisitos

- Python 3 instalado.
- Una carpeta local para analizar.
- `PyQt5` instalado para la interfaz gráfica.

## Instalacion o preparacion

Instala las dependencias desde `requirements.txt`:

```bash
pip install -r requirements.txt
```

Solo descarga o conserva estos archivos en la misma carpeta:

- `main.py`
- `contador.py`

## Forma de ejecucion

Desde la terminal, entra a la carpeta del proyecto y ejecuta:

```bash
python main.py
```

Despues, escribe la ruta de la carpeta que quieres analizar.

## Ejemplos de uso

Ejemplo de ruta en Windows:

```text
C:\Users\Usuario\Documents
```

Ejemplo de ruta relativa:

```text
.
```

Ejemplo de salida:

```text
Resumen de archivos por extension
-----------------------------------
.jpg: 3
.py: 2
.txt: 5
sin_extension: 1
-----------------------------------
Total de archivos: 11
```

## Errores comunes

- `La ruta indicada no existe.`: revisa que la ruta este escrita correctamente.
- `La ruta indicada no es una carpeta.`: ingresaste un archivo en lugar de una carpeta.
- `No tienes permisos para leer esa carpeta.`: intenta con otra carpeta o revisa permisos.
- Entrada vacia: debes escribir una ruta antes de presionar Enter.

## Limitaciones

- No recorre subcarpetas.
- No modifica, mueve ni elimina archivos.
- Los archivos sin extension se cuentan como `sin_extension`.
- Las extensiones se convierten a minusculas, por ejemplo `.JPG` se cuenta como `.jpg`.
