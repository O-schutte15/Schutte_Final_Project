
from pathlib import Path
import sqlite3

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Find the database
database_path = project_folder / "data" / "gridiron_undefeated.db"

connection = sqlite3.connect(database_path)
cursor = connection.cursor()

tables = cursor.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
""").fetchall()

for table in tables:
    table_name = table[0]

    print("\nTABLE:", table_name)

    columns = cursor.execute(
        f'PRAGMA table_info("{table_name}")'
    ).fetchall()

    for column in columns:
        print("-", column[1])

connection.close()