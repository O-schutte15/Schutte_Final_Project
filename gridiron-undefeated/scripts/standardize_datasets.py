
from pathlib import Path
import re
import pandas as pd

# Find the project folders
PROJECT_ROOT = Path(__file__).resolve().parent.parent
PROCESSED_DIR = PROJECT_ROOT / "data" / "processed"
OUTPUT_DIR = PROJECT_ROOT / "data" / "ready_for_database"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Every cleaned dataset we want to include
DATASETS = [
    "basic_stats_clean.csv",
    "passing_clean.csv",
    "rushing_clean.csv",
    "receiving_clean.csv",
    "defensive_clean.csv",
    "offensive_line_clean.csv",
    "fumbles_clean.csv",
    "modern_player_stats_clean.csv",
    "player_positions_by_season.csv",
    "player_primary_positions.csv",
]

def standardize_column_name(column):
    """Convert column names to consistent snake_case."""
    name = str(column).strip().lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)
    return name.strip("_")

for filename in DATASETS:
    source_path = PROCESSED_DIR / filename

    if not source_path.exists():
        print(f"SKIPPED (not found): {filename}")
        continue

    df = pd.read_csv(source_path, low_memory=False)

    # Standardize headers without removing any columns or rows
    df.columns = [standardize_column_name(col) for col in df.columns]

    # Make common field names consistent
    rename_columns = {
        "player": "player_name",
        "name": "player_name",
        "player_id": "player_id",
        "games": "games_played",
    }

    df = df.rename(columns=rename_columns)

    # Save a separate copy; original cleaned files stay untouched
    output_path = OUTPUT_DIR / filename
    df.to_csv(output_path, index=False)

    print(
        f"READY: {filename} | "
        f"{len(df):,} rows | {len(df.columns)} columns"
    )

print("\nStandardization complete.")
print(f"Files saved to: {OUTPUT_DIR}")
