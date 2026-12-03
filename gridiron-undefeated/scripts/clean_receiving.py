from pathlib import Path
import pandas as pd

# Locate the root folder of the project.
project_root = Path(__file__).resolve().parent.parent

# Locate the raw receiving statistics file.
receiving_file = (
    project_root
    / "data"
    / "raw"
    / "archive"
    / "Career_Stats_Receiving.csv"
)

# Locate the processed data folder.
processed_folder = project_root / "data" / "processed"

# Create the processed folder if it doesn't exist.
processed_folder.mkdir(parents=True, exist_ok=True)

# Name the cleaned output file.
output_file = processed_folder / "receiving_clean.csv"

# Load the raw dataset.
receiving_df = pd.read_csv(receiving_file)

# Keep only the columns used by the game.
receiving_df = receiving_df[
    [
        "Player Id",
        "Name",
        "Position",
        "Year",
        "Team",
        "Games Played",
        "Receptions",
        "Receiving Yards",
        "Yards Per Reception",
        "Yards Per Game",
        "Longest Reception",
        "Receiving TDs",
        "Receptions Longer than 20 Yards",
        "Receptions Longer than 40 Yards",
        "First Down Receptions"
    ]
]

# Rename the columns.
receiving_df = receiving_df.rename(
    columns={
        "Player Id": "player_id",
        "Name": "name",
        "Position": "position",
        "Year": "year",
        "Team": "team",
        "Games Played": "games_played",
        "Receptions": "receptions",
        "Receiving Yards": "receiving_yards",
        "Yards Per Reception": "yards_per_reception",
        "Yards Per Game": "yards_per_game",
        "Longest Reception": "longest_reception",
        "Receiving TDs": "receiving_tds",
        "Receptions Longer than 20 Yards": "receptions_20_plus",
        "Receptions Longer than 40 Yards": "receptions_40_plus",
        "First Down Receptions": "first_down_receptions"
    }
)

# Replace "--" with missing values.
receiving_df = receiving_df.replace("--", pd.NA)

# Keep only seasons from 1966 onward.
receiving_df = receiving_df[receiving_df["year"] >= 1966]

# List every column that should contain numbers.
numeric_columns = [
    "year",
    "games_played",
    "receptions",
    "receiving_yards",
    "yards_per_reception",
    "yards_per_game",
    "longest_reception",
    "receiving_tds",
    "receptions_20_plus",
    "receptions_40_plus",
    "first_down_receptions"
]

# Convert every numeric column into numbers.
for column in numeric_columns:
    receiving_df[column] = pd.to_numeric(
        receiving_df[column],
        errors="coerce"
    )

# Reset the row numbers.
receiving_df = receiving_df.reset_index(drop=True)

# Save the cleaned dataset.
receiving_df.to_csv(output_file, index=False)

# Display a summary.
print("Receiving data cleaned successfully!")
print(f"Rows: {len(receiving_df)}")
print(f"Saved to: {output_file}")