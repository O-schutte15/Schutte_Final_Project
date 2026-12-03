
import pandas as pd
from pathlib import Path

# Locate project folders
project_root = Path(__file__).resolve().parent.parent

raw_folder = project_root / "data" / "raw" / "archive"
processed_folder = project_root / "data" / "processed"

# Create processed folder if needed
processed_folder.mkdir(parents=True, exist_ok=True)

# Define input files
input_files = sorted(
    raw_folder.glob("stats_player_regpost_*.csv")
)

# Check that all nine seasons are present
expected_years = set(range(2017, 2026))
found_years = {
    int(file.stem.split("_")[-1])
    for file in input_files
}

if found_years != expected_years:
    raise ValueError(
        f"Expected seasons {sorted(expected_years)}, "
        f"but found {sorted(found_years)}"
    )

# Define output file
output_file = processed_folder / "modern_player_stats_clean.csv"

# Define statistics to keep
keep_columns = [
    "player_id",
    "player_name",
    "player_display_name",
    "position",
    "position_group",
    "season",
    "season_type",
    "recent_team",
    "games",

    # Passing
    "completions",
    "attempts",
    "passing_yards",
    "passing_tds",
    "passing_interceptions",
    "sacks_suffered",
    "sack_yards_lost",
    "sack_fumbles",
    "sack_fumbles_lost",

    # Rushing
    "carries",
    "rushing_yards",
    "rushing_tds",
    "rushing_fumbles",
    "rushing_fumbles_lost",

    # Receiving
    "receptions",
    "targets",
    "receiving_yards",
    "receiving_tds",
    "receiving_fumbles",
    "receiving_fumbles_lost",

    # Defense
    "def_tackles_solo",
    "def_tackles_with_assist",
    "def_tackle_assists",
    "def_tackles_for_loss",
    "def_fumbles_forced",
    "def_sacks",
    "def_sack_yards",
    "def_qb_hits",
    "def_interceptions",
    "def_interception_yards",
    "def_pass_defended",
    "def_tds",
    "def_safeties",

    # Fumbles
    "fumble_recovery_own",
    "fumble_recovery_yards_own",
    "fumble_recovery_opp",
    "fumble_recovery_yards_opp",
    "fumble_recovery_tds",
    "fumbles_total",
    "fumbles_lost_total",
    "fumbles_not_forced",
    "fumbles_out_of_bounds"
]

# Load and combine all seasons
dataframes = []

for file in input_files:
    print(f"Loading {file.name}...")

    df = pd.read_csv(file, low_memory=False)

    missing_columns = [
        column for column in keep_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"{file.name} is missing: {missing_columns}"
        )

    df = df[keep_columns].copy()

    dataframes.append(df)

# Combine all yearly datasets
modern_df = pd.concat(dataframes, ignore_index=True)

print("\nAll seasons combined.")

# Select the best season record for each player
season_priority = {
    "REG+POST": 1,
    "REG": 2,
    "POST": 3
}

modern_df["season_priority"] = (
    modern_df["season_type"].map(season_priority)
)

modern_df = modern_df.sort_values(
    "season_priority"
)

modern_df = modern_df.drop_duplicates(
    subset=["player_id", "season"],
    keep="first"
)

# Standardize player information
modern_df["name"] = (
    modern_df["player_display_name"]
    .fillna(modern_df["player_name"])
)

modern_df = modern_df.rename(columns={
    "recent_team": "team",
    "games": "games_played"
})

# Remove unnecessary source columns
modern_df = modern_df.drop(columns=[
    "player_name",
    "player_display_name",
    "season_priority"
])

# Convert statistical columns to numeric values
text_columns = {
    "player_id",
    "name",
    "position",
    "position_group",
    "season_type",
    "team"
}

for column in modern_df.columns:
    if column not in text_columns:
        modern_df[column] = pd.to_numeric(
            modern_df[column],
            errors="coerce"
        )

# Remove records without player identification
modern_df = modern_df.dropna(
    subset=["player_id", "season"]
)

modern_df["season"] = modern_df["season"].astype(int)

# Reset row numbering
modern_df = modern_df.reset_index(drop=True)

# Save cleaned dataset
modern_df.to_csv(output_file, index=False)

# Display results
print("\nModern data cleaning complete!")
print(f"Total players: {len(modern_df)}")
print(f"Total columns: {len(modern_df.columns)}")
print(
    f"Seasons: {modern_df['season'].min()} "
    f"through {modern_df['season'].max()}"
)
print(f"Saved to: {output_file}")

print("\nPosition counts:")
print(modern_df["position"].value_counts(dropna=False))

print("\nFirst five rows:")
print(modern_df.head())

# Check data cleaning worked 

# Validate cleaned dataset

print("\n--- DATA VALIDATION ---")

print("\nRecords per season:")
print(modern_df["season"].value_counts().sort_index())

print("\nDuplicate player-season records:")
print(
    modern_df.duplicated(
        subset=["player_id", "season"]
    ).sum()
)

print("\nMissing player IDs:")
print(modern_df["player_id"].isna().sum())

print("\nMissing seasons:")
print(modern_df["season"].isna().sum())