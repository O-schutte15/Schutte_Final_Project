from pathlib import Path
import pandas as pd

# Locate the root folder of the project.
project_root = Path(__file__).resolve().parent.parent

# Locate the raw Basic Stats file.
basic_stats_file = (
    project_root
    / "data"
    / "raw"
    / "archive"
    / "Basic_Stats.csv"
)

# Locate the processed data folder.
processed_folder = project_root / "data" / "processed"

# Create the processed folder if it doesn't exist.
processed_folder.mkdir(parents=True, exist_ok=True)

# Name the cleaned output file.
output_file = processed_folder / "basic_stats_clean.csv"

# Load the raw dataset.
basic_df = pd.read_csv(basic_stats_file)

# Keep only the columns used by the game.
basic_df = basic_df[
    [
        "Player Id",
        "Name",
        "Position",
        "College",
        "Height (inches)",
        "Weight (lbs)"
    ]
]

# Rename columns to a consistent format.
basic_df = basic_df.rename(
    columns={
        "Player Id": "player_id",
        "Name": "name",
        "Position": "position",
        "College": "college",
        "Height (inches)": "height_inches",
        "Weight (lbs)": "weight_lbs"
    }
)

# Replace "--" with missing values.
basic_df = basic_df.replace("--", pd.NA)

# Convert height and weight into numbers.
numeric_columns = [
    "height_inches",
    "weight_lbs"
]

for column in numeric_columns:
    basic_df[column] = pd.to_numeric(
        basic_df[column],
        errors="coerce"
    )

# Remove duplicate players.
basic_df = basic_df.drop_duplicates(subset="player_id")

# Reset the row numbers.
basic_df = basic_df.reset_index(drop=True)

# Save the cleaned dataset.
basic_df.to_csv(output_file, index=False)

print("Basic Stats cleaned successfully!")
print(f"Rows: {len(basic_df)}")
print(f"Saved to: {output_file}")