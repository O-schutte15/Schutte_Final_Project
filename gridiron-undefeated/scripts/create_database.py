
from pathlib import Path
import sqlite3
import pandas as pd
import re

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data" / "ready_for_database"
DB_PATH = PROJECT_ROOT / "data" / "gridiron_undefeated.db"

if not DATA_DIR.exists():
    raise FileNotFoundError(
        f"Could not find standardized data folder: {DATA_DIR}"
    )

connection = sqlite3.connect(DB_PATH)

csv_files = sorted(DATA_DIR.glob("*.csv"))

if not csv_files:
    raise FileNotFoundError("No CSV files found in ready_for_database.")

print("Importing datasets into SQLite...\n")

for csv_file in csv_files:
    table_name = re.sub(r"[^a-zA-Z0-9_]", "_", csv_file.stem)

    df = pd.read_csv(csv_file, low_memory=False)

    df.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print(f"Imported {table_name}: {len(df):,} rows")

    # Add useful indexes when these columns exist
    columns = set(df.columns)

    for column in ["player_id", "season", "year", "team"]:
        if column in columns:
            index_name = f"idx_{table_name}_{column}"
            connection.execute(
                f'CREATE INDEX IF NOT EXISTS "{index_name}" '
                f'ON "{table_name}" ("{column}")'
            )

connection.commit()

# Confirm which tables were created
tables = connection.execute(
    """
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
    ORDER BY name
    """
).fetchall()

print("\nDATABASE TABLES:")
for table in tables:
    print(f"- {table[0]}")

connection.close()

print(f"\nDatabase created successfully at:\n{DB_PATH}")
