
from pathlib import Path
import sqlite3
import pandas as pd

# Find the main project folder
project_folder = Path(__file__).resolve().parent.parent

# Find the CSV files
csv_folder = project_folder / "data" / "ready_for_database"

# Create a separate test database
database_path = project_folder / "data" / "gridiron_undefeated_test.db"

# Connect to the test database
connection = sqlite3.connect(database_path)

# Create the roster table
schema_path = project_folder / "database" / "schema.sql"

with open(schema_path, "r") as file:
    connection.executescript(file.read())

# Import each CSV file into SQLite
for csv_file in csv_folder.glob("*.csv"):
    table_name = csv_file.stem

    print("Importing:", table_name)

    data = pd.read_csv(csv_file, low_memory=False)

    data.to_sql(
        table_name,
        connection,
        if_exists="replace",
        index=False
    )

    print("Imported", len(data), "records.")


connection.close()

print("Database successfully created!")