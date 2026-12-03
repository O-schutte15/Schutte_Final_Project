from pathlib import Path
import pandas as pd

# Locate the root folder of the project.
project_root = Path(__file__).resolve().parent.parent

# Locate the raw offensive line statistics file.
oline_file = (
    project_root
    / "data"
    / "raw"
    / "archive"
    / "Career_Stats_Offensive_Line.csv"
)

# Locate the processed data folder.
processed_folder = project_root / "data" / "processed"

# Create the processed folder if it doesn't exist.
processed_folder.mkdir(parents=True, exist_ok=True)

# Name the cleaned output file.
output_file = processed_folder / "offensive_line_clean.csv"

# Load the raw dataset.
oline_df = pd.read_csv(oline_file)

# Keep only the columns used by the game.
oline_df = oline_df[
    [
        "Player Id",
        "Name",
        "Position",
        "Year",
        "Team",
        "Games Played",
        "Games Started"
    ]
]

# Rename the columns.
oline_df = oline_df.rename(
    columns={
        "Player Id": "player_id",
        "Name": "name",
        "Position": "position",
        "Year": "year",
        "Team": "team",
        "Games Played": "games_played",
        "Games Started": "games_started"
    }
)

# Replace "--" with missing values.
oline_df = oline_df.replace("--", pd.NA)

# Keep only seasons from 1966 onward.
oline_df = oline_df[
    oline_df["year"] >= 1966
]

# List every column that should contain numbers.
numeric_columns = [
    "year",
    "games_played",
    "games_started"
]

# Convert every numeric column into numbers.
for column in numeric_columns:
    oline_df[column] = pd.to_numeric(
        oline_df[column],
        errors="coerce"
    )

# Reset the row numbers.
oline_df = oline_df.reset_index(drop=True)

# Save the cleaned dataset.
oline_df.to_csv(output_file, index=False)

# Display a summary.
print("Offensive line data cleaned successfully!")
print(f"Rows: {len(oline_df)}")
print(f"Columns: {len(oline_df.columns)}")
print(f"Saved to: {output_file}")

# Display the first five rows.
print("\nFirst Five Rows")
print(oline_df.head())

# Display the data types.
print("\nData Types")
print(oline_df.dtypes)

# Display the dataset shape.
print("\nDataset Shape")
print(oline_df.shape)