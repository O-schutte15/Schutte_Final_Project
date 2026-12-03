from pathlib import Path
import pandas as pd

# Locate the root folder of the project.
project_root = Path(__file__).resolve().parent.parent

# Locate the raw rushing statistics file.
rushing_file = (
    project_root
    / "data"
    / "raw"
    / "archive"
    / "Career_Stats_Rushing.csv"
)

# Locate the processed data folder.
processed_folder = project_root / "data" / "processed"

# Create the processed folder if it doesn't exist.
processed_folder.mkdir(parents=True, exist_ok=True)

# Name the cleaned output file.
output_file = processed_folder / "rushing_clean.csv"

# Load the raw dataset.
rushing_df = pd.read_csv(rushing_file)

# Keep only the columns used by the game.
rushing_df = rushing_df[
    [
        "Player Id",
        "Name",
        "Position",
        "Year",
        "Team",
        "Games Played",
        "Rushing Attempts",
        "Rushing Attempts Per Game",
        "Rushing Yards",
        "Yards Per Carry",
        "Rushing Yards Per Game",
        "Rushing TDs",
        "Longest Rushing Run",
        "Rushing First Downs",
        "Percentage of Rushing First Downs",
        "Rushing More Than 20 Yards",
        "Rushing More Than 40 Yards"
    ]
]

# Rename the columns.
rushing_df = rushing_df.rename(
    columns={
        "Player Id": "player_id",
        "Name": "name",
        "Position": "position",
        "Year": "year",
        "Team": "team",
        "Games Played": "games_played",
        "Rushing Attempts": "rushing_attempts",
        "Rushing Attempts Per Game": "rush_attempts_per_game",
        "Rushing Yards": "rushing_yards",
        "Yards Per Carry": "yards_per_carry",
        "Rushing Yards Per Game": "rush_yards_per_game",
        "Rushing TDs": "rushing_tds",
        "Longest Rushing Run": "longest_run",
        "Rushing First Downs": "rushing_first_downs",
        "Percentage of Rushing First Downs": "first_down_percentage",
        "Rushing More Than 20 Yards": "rushes_20_plus",
        "Rushing More Than 40 Yards": "rushes_40_plus"
    }
)

# Replace "--" with missing values.
rushing_df = rushing_df.replace("--", pd.NA)

# Keep only seasons from 1966 onward.
rushing_df = rushing_df[rushing_df["year"] >= 1966]

# List every column that should contain numbers.
numeric_columns = [
    "year",
    "games_played",
    "rushing_attempts",
    "rush_attempts_per_game",
    "rushing_yards",
    "yards_per_carry",
    "rush_yards_per_game",
    "rushing_tds",
    "longest_run",
    "rushing_first_downs",
    "first_down_percentage",
    "rushes_20_plus",
    "rushes_40_plus"
]

# Convert every numeric column into numbers.
for column in numeric_columns:
    rushing_df[column] = pd.to_numeric(
        rushing_df[column],
        errors="coerce"
    )

# Reset the row numbers.
rushing_df = rushing_df.reset_index(drop=True)

# Save the cleaned dataset.
rushing_df.to_csv(output_file, index=False)

print("Rushing data cleaned successfully!")
print(f"Rows: {len(rushing_df)}")
print(f"Saved to: {output_file}")