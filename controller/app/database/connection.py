import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATABASE_PATH = BASE_DIR / "cloud.db"

def get_database_connection():
    connection = sqlite3.connect(DATABASE_PATH)
    return connection

def create_files_table():

    connection = get_database_connection()

    cursor = connection.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS files (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    file_id Text UNIQUE NOT NULL,
    original_filename Text NOT NULL,
    stored_filename Text NOT NULL,
    storage_node Text NOT NULL,
    file_size INTEGER NOT NULL,
    upload_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

    connection.commit()
    connection.close()

def save_file_metadata(
        file_id,
        original_filename,
        stored_filename,
        storage_node,
        file_size
):
    connection = get_database_connection()

    cursor = connection.cursor()

    cursor.execute("""
    INSERT INTO files(
    file_id,
    original_filename,
    stored_filename,
    storage_node,
    file_size
    )
    VALUES(?, ?, ?, ?, ?)
""",(
    file_id,
    original_filename,
    stored_filename,
    storage_node,
    file_size
))
    connection.commit()
    connection.close()

def get_all_files():

    connection = get_database_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            file_id,
            original_filename,
            stored_filename,
            storage_node,
            file_size,
            upload_time
        FROM files
        ORDER BY upload_time DESC
    """)

    files = cursor.fetchall()

    connection.close()

    return files