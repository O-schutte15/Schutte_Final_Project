from pathlib import Path
import pandas as pd

# Locate the root folder of the project.
project_root = Path(__file__).resolve().parent.parent

# Locate the raw fumbles statistics file.
fumbles_file = (
    project_root
    / "data"
    / "raw"
    / "archive"
    / "Career_Stats_Fumbles.csv"
)

# Locate the processed data folder.
processed_folder = project_root / "data" / "processed"

# Create the processed folder if it doesn't exist.
processed_folder.mkdir(parents=True, exist_ok=True)

# Name the cleaned output file.
output_file = processed_folder / "fumbles_clean.csv"

# Load the raw dataset.
fumbles_df = pd.read_csv(fumbles_file)

# Keep only the columns used by the game.
fumbles_df = fumbles_df[
    [
        "Player Id",
        "Name",
        "Position",
        "Year",
        "Team",
        "Games Played",
        "Fumbles",
        "Fumbles Lost",
        "Forced Fumbles",
        "Own Fumbles Recovered",
        "Opponent Fumbles Recovered",
        "Own Fumble Return Yards",
        "Opponent Fumble Return Yards",
        "Fumble Return TDs",
        "Out of Bounds Fumbles"
    ]
]

# Rename the columns.
fumbles_df = fumbles_df.rename(
    columns={
        "Player Id": "player_id",
        "Name": "name",
        "Position": "position",
        "Year": "year",
        "Team": "team",
        "Games Played": "games_played",
        "Fumbles": "fumbles",
        "Fumbles Lost": "fumbles_lost",
        "Forced Fumbles": "forced_fumbles",
        "Own Fumbles Recovered": "own_fumbles_recovered",
        "Opponent Fumbles Recovered": "opponent_fumbles_recovered",
        "Own Fumble Return Yards": "own_fumble_return_yards",
        "Opponent Fumble Return Yards": "opponent_fumble_return_yards",
        "Fumble Return TDs": "fumble_return_tds",
        "Out of Bounds Fumbles": "out_of_bounds_fumbles"
    }
)

# Replace "--" with missing values.
fumbles_df = fumbles_df.replace("--", pd.NA)

# Keep only seasons from 1966 onward.
fumbles_df = fumbles_df[
    fumbles_df["year"] >= 1966
]

# List every column that should contain numbers.
numeric_columns = [
    "year",
    "games_played",
    "fumbles",
    "fumbles_lost",
    "forced_fumbles",
    "own_fumbles_recovered",
    "opponent_fumbles_recovered",
    "own_fumble_return_yards",
    "opponent_fumble_return_yards",
    "fumble_return_tds",
    "out_of_bounds_fumbles"
]

# Convert every numeric column into numbers.
for column in numeric_columns:
    fumbles_df[column] = pd.to_numeric(
        fumbles_df[column],
        errors="coerce"
    )

# Reset the row numbers.
fumbles_df = fumbles_df.reset_index(drop=True)

# Save the cleaned dataset.
fumbles_df.to_csv(output_file, index=False)

# Display a summary.
print("Fumbles data cleaned successfully!")
print(f"Rows: {len(fumbles_df)}")
print(f"Columns: {len(fumbles_df.columns)}")
print(f"Saved to: {output_file}")

# Display the first five rows.
print("\nFirst Five Rows")
print(fumbles_df.head())

# Display the data types.
print("\nData Types")
print(fumbles_df.dtypes)

# Display the dataset shape.
print("\nDataset Shape")
print(fumbles_df.shape)