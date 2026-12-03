
import pandas as pd
from pathlib import Path
from collections import defaultdict
import re

# Locate project folders
ROOT = Path(__file__).resolve().parent.parent
PROCESSED = ROOT / "data" / "processed"

# Historical and modern datasets
DATASETS = [
    "passing_clean.csv",
    "rushing_clean.csv",
    "receiving_clean.csv",
    "defensive_clean.csv",
    "offensive_line_clean.csv",
    "fumbles_clean.csv",
    "modern_player_stats_clean.csv"
]

def normalize_column(column):
    return re.sub(r"[^a-z0-9]", "", column.lower())

def clean_value(value):
    if pd.isna(value):
        return ""
    value = str(value).strip()
    if value in ("", "--", "nan", "None"):
        return ""
    return value

def clean_year(value):
    try:
        if pd.isna(value):
            return None
        return int(float(value))
    except (ValueError, TypeError):
        return None

# Store every player we encounter, including players
# whose positions are currently missing.
players = {}

# Store unique player-season-position combinations.
position_records = {}

print("BUILDING PLAYER POSITION DATA")

for filename in DATASETS:
    file_path = PROCESSED / filename

    if not file_path.exists():
        print(f"Skipping missing file: {filename}")
        continue

    df = pd.read_csv(file_path, low_memory=False)

    columns = {
        normalize_column(column): column
        for column in df.columns
    }

    id_col = columns.get("playerid")
    name_col = columns.get("name")
    position_col = columns.get("position")
    year_col = columns.get("year") or columns.get("season")

    if not id_col or not name_col:
        print(f"Skipping {filename}: missing player ID or name")
        continue

    if not position_col or not year_col:
        print(f"Skipping {filename}: missing position or season")
        continue

    for _, row in df.iterrows():
        player_id = clean_value(row[id_col]).lower()
        name = clean_value(row[name_col])
        position = clean_value(row[position_col]).upper()
        year = clean_year(row[year_col])

        if not player_id:
            continue

        if player_id not in players:
            players[player_id] = name
        elif not players[player_id] and name:
            players[player_id] = name

        if not position or year is None:
            continue

        key = (player_id, year, position)

        if key not in position_records:
            position_records[key] = {
                "player_id": player_id,
                "player_name": name or players[player_id],
                "season": year,
                "position": position,
                "sources": set()
            }

        position_records[key]["sources"].add(filename)

    print(f"Processed: {filename}")

# Build player positions by season
season_rows = []

for record in position_records.values():
    season_rows.append({
        "player_id": record["player_id"],
        "player_name": record["player_name"],
        "season": record["season"],
        "position": record["position"],
        "sources": " | ".join(sorted(record["sources"]))
    })

season_df = pd.DataFrame(season_rows)

if not season_df.empty:
    season_df = season_df.sort_values(
        ["player_name", "season", "position"]
    )

# Count distinct seasons played at each position
position_counts = defaultdict(set)

for record in position_records.values():
    key = (record["player_id"], record["position"])
    position_counts[key].add(record["season"])

# Build primary position summary
summary_rows = []

for player_id, name in players.items():
    counts = {
        position: len(seasons)
        for (pid, position), seasons in position_counts.items()
        if pid == player_id
    }

    if not counts:
        summary_rows.append({
            "player_id": player_id,
            "player_name": name,
            "all_positions": "",
            "position_season_counts": "",
            "primary_position": "",
            "status": "unknown"
        })
        continue

    highest_count = max(counts.values())

    primary_positions = [
        position for position, count in counts.items()
        if count == highest_count
    ]

    primary_position = (
        primary_positions[0]
        if len(primary_positions) == 1
        else ""
    )

    summary_rows.append({
        "player_id": player_id,
        "player_name": name,
        "all_positions": " / ".join(sorted(counts)),
        "position_season_counts": " | ".join(
            f"{position}: {counts[position]}"
            for position in sorted(counts)
        ),
        "primary_position": primary_position,
        "status": (
            "assigned"
            if len(primary_positions) == 1
            else "tie_review"
        )
    })

summary_df = pd.DataFrame(summary_rows)

# Save new datasets without changing existing files
season_output = PROCESSED / "player_positions_by_season.csv"
summary_output = PROCESSED / "player_primary_positions.csv"

season_df.to_csv(season_output, index=False)
summary_df.to_csv(summary_output, index=False)

# Print results
print("\nPOSITION DATA COMPLETE")
print("----------------------")
print("Players found:", len(summary_df))
print("Player-season-position records:", len(season_df))
print("Players with primary positions:",
      (summary_df["status"] == "assigned").sum())
print("Players with tied positions:",
      (summary_df["status"] == "tie_review").sum())
print("Players with unknown positions:",
      (summary_df["status"] == "unknown").sum())

print("\nPRIMARY POSITION COUNTS:")
print(
    summary_df["primary_position"]
    .replace("", "Unassigned")
    .value_counts()
    .to_string()
)

print("\nFILES CREATED:")
print(season_output.name)
print(summary_output.name)
