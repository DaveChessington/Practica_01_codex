import sqlite3
from sqlite3 import Connection
from datetime import datetime
from typing import List, Tuple


def init_db(db_path: str = "history.db") -> Connection:
    """Connecta a la BD SQLite y crea la tabla de historial si no existe."""
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            path TEXT NOT NULL,
            queried_at TEXT NOT NULL
        )
        """
    )
    conn.commit()
    return conn


def insert_history(conn: Connection, path: str) -> None:
    """Inserta una nueva ruta consultada con marca de tiempo."""
    try:
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO history (path, queried_at) VALUES (?, ?)",
            (path, datetime.utcnow().isoformat()),
        )
        conn.commit()
    except Exception:
        conn.rollback()


def fetch_history(conn: Connection, limit: int = 100) -> List[Tuple[int, str, str]]:
    """Consulta el historial ordenado por fecha descendente."""
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, path, queried_at FROM history ORDER BY queried_at DESC LIMIT ?",
        (limit,)
    )
    return cursor.fetchall()


def format_history_rows(rows: List[Tuple[int, str, str]]) -> List[str]:
    """Formatea las tuplas de historial para mostrar en la interfaz."""
    formatted = []
    for _id, path, queried_at in rows:
        try:
            dt = datetime.fromisoformat(queried_at)
            ts = dt.strftime("%Y-%m-%d %H:%M:%S")
        except Exception:
            ts = queried_at
        formatted.append(f"{ts} — {path}")
    return formatted
