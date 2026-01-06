import sqlite3
from pathlib import Path


def get_db_connection(db_path: str):
    """
    Create and return a SQLite database connection.
    """
    conn = sqlite3.connect(db_path)
    return conn


def initialize_database(db_path: str, schema_path: str):
    """
    Create database and execute schema.sql
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()

    with open(schema_path, "r", encoding="utf-8") as f:
        schema_sql = f.read()

    # cursor.executescript(schema_sql)
    schema_sql = schema_sql.replace("CREATE TABLE ", "CREATE TABLE IF NOT EXISTS ")
    cursor.executescript(schema_sql)
    conn.commit()
    conn.close()
