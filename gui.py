import os
from PyQt5 import uic
from PyQt5.QtWidgets import QMainWindow, QFileDialog, QListWidgetItem
from typing import Any
from pathlib import Path
import db
from contador import contar_archivos_por_extension


class MainWindow(QMainWindow):
    def __init__(self, db_path: str = "history.db"):
        super().__init__()
        uic.loadUi(os.path.join(os.path.dirname(__file__), "gui.ui"), self)

        self.conn = db.init_db(db_path)

        self.browseButton.clicked.connect(self.handle_browse)
        self.runButton.clicked.connect(self.handle_run)
        self.historyListWidget.itemDoubleClicked.connect(self.handle_history_double)

        self.refresh_history()

    def handle_browse(self) -> None:
        """Abre un QFileDialog para seleccionar carpeta y la coloca en el campo."""
        try:
            directory = QFileDialog.getExistingDirectory(self, "Selecciona carpeta", str(Path.home()))
            if directory:
                self.pathLineEdit.setText(directory)
        except Exception as e:
            self.resultsTextEdit.setPlainText(f"Error al abrir el diálogo: {e}")

    def handle_run(self) -> None:
        """Ejecuta la lógica principal usando la ruta del campo y muestra resultados."""
        ruta = self.pathLineEdit.text().strip()
        if not ruta:
            self.resultsTextEdit.setPlainText("Error: ingresa una ruta antes de ejecutar.")
            return

        try:
            conteo = contar_archivos_por_extension(ruta)
            total = sum(conteo.values())
            if total == 0:
                texto = "No se encontraron archivos en la carpeta indicada."
            else:
                lines = ["Resumen de archivos por extension", "-" * 35]
                for extension, cantidad in sorted(conteo.items()):
                    lines.append(f"{extension}: {cantidad}")
                lines.append("-" * 35)
                lines.append(f"Total de archivos: {total}")
                texto = "\n".join(lines)

            self.resultsTextEdit.setPlainText(texto)

            try:
                db.insert_history(self.conn, ruta)
            except Exception:
                pass

            self.refresh_history()

        except FileNotFoundError as err:
            self.resultsTextEdit.setPlainText(f"Error: {err}")
        except NotADirectoryError as err:
            self.resultsTextEdit.setPlainText(f"Error: {err}")
        except PermissionError:
            self.resultsTextEdit.setPlainText("Error: no tienes permisos para leer esa carpeta.")
        except Exception as err:
            self.resultsTextEdit.setPlainText(f"Error inesperado: {err}")

    def refresh_history(self) -> None:
        """Carga el historial desde la BD y lo muestra en el QListWidget."""
        try:
            rows = db.fetch_history(self.conn, limit=200)
            formatted = db.format_history_rows(rows)
            self.historyListWidget.clear()
            for text in formatted:
                item = QListWidgetItem(text)
                self.historyListWidget.addItem(item)
        except Exception:
            pass

    def handle_history_double(self, item: Any) -> None:
        """Al hacer doble click, coloca la ruta y ejecuta la consulta."""
        try:
            parts = item.text().split("—", 1)
            if len(parts) == 2:
                path = parts[1].strip()
                self.pathLineEdit.setText(path)
                self.handle_run()
        except Exception:
            pass
