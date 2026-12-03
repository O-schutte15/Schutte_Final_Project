from pathlib import Path
import pandas as pd

# Locate the root folder of the project.
project_root = Path(__file__).resolve().parent.parent

# Locate the raw passing statistics file.
passing_file = (
    project_root
    / "data"
    / "raw"
    / "archive"
    / "Career_Stats_Passing.csv"
)

# Locate the folder for cleaned datasets.
processed_folder = project_root / "data" / "processed"

# Create the processed folder if it doesn't already exist.
processed_folder.mkdir(parents=True, exist_ok=True)

# Name the cleaned output file.
output_file = processed_folder / "passing_clean.csv"

# Load the raw passing data.
passing_df = pd.read_csv(passing_file)

# Replace "--" with missing values.
passing_df = passing_df.replace("--", pd.NA)

# Keep only seasons from 1966 onward.
passing_df = passing_df[passing_df["Year"] >= 1966]

# List every column that should contain numbers.
numeric_columns = [
    "Games Played",
    "Passes Attempted",
    "Passes Completed",
    "Completion Percentage",
    "Pass Attempts Per Game",
    "Passing Yards",
    "Passing Yards Per Attempt",
    "Passing Yards Per Game",
    "TD Passes",
    "Percentage of TDs per Attempts",
    "Ints",
    "Int Rate",
    "Longest Pass",
    "Passes Longer than 20 Yards",
    "Passes Longer than 40 Yards",
    "Sacks",
    "Sacked Yards Lost",
    "Passer Rating"
]

# Convert each numeric column from text into numbers.
for column in numeric_columns:
    passing_df[column] = pd.to_numeric(
        passing_df[column],
        errors="coerce"
    )

# Reset the row numbers after removing seasons.
passing_df = passing_df.reset_index(drop=True)

# Save the cleaned dataset.
passing_df.to_csv(output_file, index=False)

print("Passing data cleaned successfully!")
print(f"Rows Remaining: {len(passing_df)}")
print(f"Saved To: {output_file}")