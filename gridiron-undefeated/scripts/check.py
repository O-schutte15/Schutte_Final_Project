from pathlib import Path
import pandas as pd

# Locate the root folder of the project.
project_root = Path(__file__).resolve().parent.parent

# Locate the cleaned passing dataset.
passing_file = (
    project_root
    / "data"
    / "processed"
    / "passing_clean.csv"
)

# Load the cleaned dataset.
passing_df = pd.read_csv(passing_file)

# Display the earliest and latest seasons.
print("Earliest Year:", passing_df["Year"].min())
print("Latest Year:", passing_df["Year"].max())