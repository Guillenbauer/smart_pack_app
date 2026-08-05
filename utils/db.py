import sqlite3
import pandas as pd
import os
import io
from typing import Optional

DB_PATH = "data/packing_database.sqlite"

def init_db():
    os.makedirs("data", exist_ok=True)
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS packing_lists (
                id TEXT PRIMARY KEY,
                data_json TEXT NOT NULL,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.commit()

def save_list(list_id: str, df: pd.DataFrame):
    data_json = df.to_json(orient="records")
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("""
            INSERT INTO packing_lists (id, data_json, updated_at)
            VALUES (?, ?, CURRENT_TIMESTAMP)
            ON CONFLICT(id) DO UPDATE SET
                data_json=excluded.data_json,
                updated_at=CURRENT_TIMESTAMP
        """, (list_id, data_json))
        conn.commit()

def load_list(list_id: str) -> Optional[pd.DataFrame]:
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT data_json FROM packing_lists WHERE id = ?", (list_id,))
        row = cursor.fetchone()
        if row and row[0]:
            # Usamos io.StringIO para que Pandas entienda que es un texto JSON y no un archivo
            return pd.read_json(io.StringIO(row[0]), orient="records")
    return None