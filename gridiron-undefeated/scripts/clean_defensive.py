from pathlib import Path
import pandas as pd

# Locate the root folder of the project.
project_root = Path(__file__).resolve().parent.parent

# Locate the raw defensive statistics file.
defensive_file = (
    project_root
    / "data"
    / "raw"
    / "archive"
    / "Career_Stats_Defensive.csv"
)

# Locate the processed data folder.
processed_folder = project_root / "data" / "processed"

# Create the processed folder if it doesn't exist.
processed_folder.mkdir(parents=True, exist_ok=True)

# Name the cleaned output file.
output_file = processed_folder / "defensive_clean.csv"

# Load the raw dataset.
defensive_df = pd.read_csv(defensive_file)

# Keep only the columns used by the game.
defensive_df = defensive_df[
    [
        "Player Id",
        "Name",
        "Position",
        "Year",
        "Team",
        "Games Played",
        "Total Tackles",
        "Solo Tackles",
        "Assisted Tackles",
        "Sacks",
        "Safties",
        "Passes Defended",
        "Ints",
        "Ints for TDs",
        "Int Yards"
    ]
]

# Rename the columns.
defensive_df = defensive_df.rename(
    columns={
        "Player Id": "player_id",
        "Name": "name",
        "Position": "position",
        "Year": "year",
        "Team": "team",
        "Games Played": "games_played",
        "Total Tackles": "total_tackles",
        "Solo Tackles": "solo_tackles",
        "Assisted Tackles": "assisted_tackles",
        "Sacks": "sacks",
        "Safties": "safeties",
        "Passes Defended": "passes_defended",
        "Ints": "interceptions",
        "Ints for TDs": "interception_tds",
        "Int Yards": "interception_yards"
    }
)

# Replace "--" with missing values.
defensive_df = defensive_df.replace("--", pd.NA)

# Keep only seasons from 1966 onward.
defensive_df = defensive_df[
    defensive_df["year"] >= 1966
]

# List every column that should contain numbers.
numeric_columns = [
    "year",
    "games_played",
    "total_tackles",
    "solo_tackles",
    "assisted_tackles",
    "sacks",
    "safeties",
    "passes_defended",
    "interceptions",
    "interception_tds",
    "interception_yards"
]

# Convert every numeric column into numbers.
for column in numeric_columns:
    defensive_df[column] = pd.to_numeric(
        defensive_df[column],
        errors="coerce"
    )

# Reset the row numbers.
defensive_df = defensive_df.reset_index(drop=True)

# Save the cleaned dataset.
defensive_df.to_csv(output_file, index=False)

# Display a summary.
print("Defensive data cleaned successfully!")
print(f"Rows: {len(defensive_df)}")
print(f"Columns: {len(defensive_df.columns)}")
print(f"Saved to: {output_file}")

# Display the first five rows.
print("\nFirst Five Rows")
print(defensive_df.head())

# Display the data types.
print("\nData Types")
print(defensive_df.dtypes)

# Display the dataset shape.
print("\nDataset Shape")
print(defensive_df.shape)